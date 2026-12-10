---
title: "proteinbatcher — Transparency: AI-assisted part review"
author: "qpda-review (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: proteinbatcher
  part: transparency
  components:
    - name: ProteinBatcher
      repository: https://github.com/bioc/ProteinBatcher
      version: ffbf19397bf870f036fd6920889c236a320c6e35
      commit: ffbf19397bf870f036fd6920889c236a320c6e35
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: TRN-PRV-VALUE
      verdict: "✓"
      reason: "The imputed output records each value's observed/imputed history via metadata(se)$imputation_map and rowData(se)$imputed; filtering is whole-protein and its history is recorded in the removed table. See 1."
    - criterion: TRN-PRV-STEP
      verdict: "✗"
      reason: "No processing-step parameters (percent_missing, imputation threshold/ldv_source, formula, contrasts, reference_condition) are recorded with the output; only the per-cell imputation map is stored. See 2."
    - criterion: TRN-STD-REPRO
      verdict: "not claimed"
      reason: "No associated publication makes performance claims, so G1.5 does not apply to this tool. See 3."
  features:
    - label: per-value filtering and imputation provenance
      status: found
      implementation: "impute_se() writes metadata(se)$imputation_map (per-cell \"none\"|\"mean\"|\"ldv\") and rowData(se)$imputed; filter_se_missing() returns a removed data.frame; .pp_write_filtered() writes <experiment>_filtered_out_proteins.csv; run_proteomics_pipeline() calls these."
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L120-L122; https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L151-L163; https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L244-L248; https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L292-L301"
      documentation: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L184-L185; https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L295-L304"
    - label: automated per-step visual QC
      status: not found
    - label: analysis report (HTML or PDF)
      status: not found
  new_features: []
  defects:
    - summary: "The vignette lists replicate, batch and donor_id as required annotation columns, but the validator requires only file, sample, sample_name and condition, and NEWS says these are optional."
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L144-L162; https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L188-L198; https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/NEWS.md#L7-L10"
    - summary: "impute_se() documents ldv_source as c(\"global\",\"per_condition\") but .impute_validate_inputs() uses match.arg() with choices c(\"global\",\"per-condition\"), so the documented value \"per_condition\" is rejected."
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L249-L251; https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L4-L12; https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/impute_se.Rd#L22"
    - summary: "The vignette says that with plots = FALSE the pipeline writes no files, but the filtered-out and before/after imputation CSVs are written unconditionally (outside the if (plots) block)."
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L238-L241; https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L293; https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L300; https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L322"
  not_run:
    - "The package was not installed and no code was executed; all evidence is source-traced from the checked-out files. Nothing of the tool was run."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: proteinbatcher
> Part: transparency
> Components, each to be cloned at the given version:
> - ProteinBatcher: https://github.com/bioc/ProteinBatcher at ffbf19397bf870f036fd6920889c236a320c6e35
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from https://github.com/wolski/qpda-partlist-review at 912e504db7a59dfd339b80b940f5d85af7d351ca.

# Method

- Components cloned: ProteinBatcher at ffbf19397bf870f036fd6920889c236a320c6e35.
- Commands run, verbatim, with their exit status:
  - `git init -q src/ProteinBatcher && git -C src/ProteinBatcher fetch -q --depth 1 https://github.com/bioc/ProteinBatcher ffbf19397bf870f036fd6920889c236a320c6e35 && git -C src/ProteinBatcher checkout -q --detach FETCH_HEAD && git -C src/ProteinBatcher rev-parse HEAD` → exit 0 (HEAD = ffbf19397bf870f036fd6920889c236a320c6e35)
  - `git -C src/ProteinBatcher rev-parse HEAD` → exit 0 (ffbf19397bf870f036fd6920889c236a320c6e35)
  - Read-only inspection: `ls`, `cat`, `nl -ba`, `grep -rn`, `find` over `src/ProteinBatcher` (README, DESCRIPTION, NAMESPACE, NEWS, R/, man/, vignettes/, tests/, inst/) → exit 0.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

ProteinBatcher's transparency story is limited: it records per-value imputation provenance (a per-cell `imputation_map` and a row-level `imputed` flag) and writes before/after imputation CSV tables plus a filtered-out-proteins table, but it does not record processing-step parameters with its output, does not generate automated per-step visual QC, and does not produce a consolidated HTML/PDF analysis report. It has no associated publication, so the reproducibility-of-publication-claims standard does not apply.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| TRN-PRV-VALUE | ✓ | The imputed output records each value's observed/imputed history (`metadata(se)$imputation_map`, `rowData(se)$imputed`); filtering is whole-protein and its history is recorded in the removed table. See 1. |
| TRN-PRV-STEP | ✗ | Processing-step parameters (`percent_missing`, imputation `threshold`/`ldv_source`, formula, contrasts, `reference_condition`) are not recorded with the output. See 2. |
| TRN-STD-REPRO | not claimed | No associated publication makes performance claims, so G1.5 is not applicable. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| per-value filtering and imputation provenance | found | [impute_se()](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L120-L122), [filter_se_missing() / removed table](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L151-L163), [.pp_write_filtered()](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L244-L248), [run_proteomics_pipeline() wiring](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L292-L301); [documentation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L184-L185), [vignette](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L295-L304) |
| automated per-step visual QC | not found | |
| analysis report (HTML or PDF) | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| (none) | |

# Details

## 1. TRN-PRV-VALUE: the output records each value's observed/imputed history

The imputation entry point records the fate of every cell of the assay matrix. `impute_se()` builds a per-cell `imp_map` matrix of `"none" | "mean" | "ldv"` and, on write-back, stores it as `metadata(se_out)$imputation_map` and adds a row-level `rowData(se_out)$imputed` flag (any cell imputed). The filtering step removes whole proteins (rows), not individual values, and returns a `removed` data.frame with `protein_id`, `gene_name` and a `reason` string that embeds the threshold; `run_proteomics_pipeline()` writes that to `<experiment>_filtered_out_proteins.csv`. Because missingness filtering in this tool operates at the protein/row level, "filtered" history is recorded per feature rather than per value; observed/imputed history is recorded per value. Tests assert that `imputation_map` is a matrix whose entries are in `c("none","mean","ldv")` and that the `imputed` column exists.

- [impute_se writes metadata(se)$imputation_map and rowData(se)$imputed](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L120-L122)
- [filter_se_missing builds the removed data.frame with reason](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L151-L163)
- [.pp_write_filtered writes the filtered-out-proteins CSV](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L244-L248)
- [run_proteomics_pipeline calls filter/impute and writes before/after + removed tables](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L292-L301)
- [documentation of the per-cell imputation_map](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L184-L185)
- [vignette: CSV summaries of filtering and imputation before/after](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L295-L304)
- [test asserting imputation_map and imputed flag](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-impute_se.R#L53-L60)

## 2. TRN-PRV-STEP: processing steps and their parameters are not recorded with the output

The documented return value of `run_proteomics_pipeline()` is `se_raw`, `se_filt`, `removed`, `se_imp`, `effects`. None of these carries the step parameters. The only per-step information stored in the returned objects is `metadata(se)$imputation_map` (which values were imputed) plus `rowData(se)$imputed`; the filter percentage, the imputation `threshold` and `ldv_source`, the design `formula`, the `tests`/`tests_interaction` contrasts and `reference_condition` are not written to any metadata, log or file. A scan of every `metadata()` assignment in `R/` shows only `imputation_map`, `exp_type`, `level`, `log2transform`, `exp` and `lfq_type` are ever recorded. The filtering `reason` string in the removed table embeds the threshold (`>= %.2f within any condition`), which is the only parameter captured at all. So each processing step's parameters are not recorded with the output.

- [documented return value of run_proteomics_pipeline](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L189-L206)
- [all metadata() assignments in the package (imputation_map, exp_type, level, log2transform, exp, lfq_type)](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L120-L122)
- [make_se_customized stores only log2transform/exp/lfq_type/exp_type/level in metadata](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L482); [exp_type/level set after import](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L558-L559)
- [imputation threshold/ldv_source are explicit parameters but never stored](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L298-L301)

## 3. TRN-STD-REPRO: no associated publication to reproduce

The standard G1.5 applies to code that reproduces results claimed in associated publications. ProteinBatcher has no citation, no `inst/CITATION` or `.bib`, no paper reference in `DESCRIPTION`, and the only use of the word "publication" is "publication-ready volcano plots" (a figure-quality claim, not a performance claim). With no associated publication making performance claims, there is nothing to reproduce, so the criterion is not claimed.

- [DESCRIPTION has no citation/paper reference](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/DESCRIPTION#L1-L42)
- [package-level docs list only the repo and bug tracker, no publication](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/ProteinBatcher-package.Rd#L12-L16)
- [only "publication" mention is a figure-quality claim](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/README.md#L5)

# Defects noticed

- The vignette lists `replicate`, `batch` and `donor_id` as *required* annotation columns, but `.pp_validate_inputs()` requires only `file`, `sample`, `sample_name`, `condition`, and NEWS 0.99.7 states these three are now optional. [vignette](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L144-L162), [validator](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L188-L198), [NEWS](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/NEWS.md#L7-L10).
- `impute_se()` documents `ldv_source = c("global","per_condition")` (underscore) but `.impute_validate_inputs()` calls `match.arg()` with choices `c("global","per-condition")` (hyphen), so the documented value `"per_condition"` would be rejected. [impute_se signature](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L249-L251), [validator](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L4-L12), [impute_se.Rd](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/impute_se.Rd#L22).
- The vignette states that with `plots = FALSE` the pipeline "does not write any files", but the filtered-out-proteins CSV (`.pp_write_filtered`) and the before/after imputation CSVs (`.pp_write_before_after`) are written unconditionally, outside the `if (plots)` block. [vignette](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L238-L241), [unconditional writes](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L293), [unconditional writes](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L300), [plots gate](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L322).

# Not run

- The package was not installed and no tool code was executed; all evidence is source-traced from the checked-out files. Nothing of the tool was run, so behaviour (e.g. whether the documented `"per_condition"` value actually errors at runtime) was not verified by execution.
