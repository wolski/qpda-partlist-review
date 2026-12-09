---
title: "ProteinBatcher — Filtering: AI-assisted part review"
author: "wolski (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: proteinbatcher
  part: filtering
  components:
    - name: ProteinBatcher
      repository: https://github.com/bioc/ProteinBatcher
      version: ffbf19397bf870f036fd6920889c236a320c6e35
      commit: ffbf19397bf870f036fd6920889c236a320c6e35
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: FLT-STD-DOC
      verdict: "✓"
      reason: "The filter's rule is documented and its statistical terms are defined; it is a generic missingness rule, not a published method, so no primary reference is required. See 1."
    - criterion: FLT-UNB-LABELS
      verdict: "✗"
      reason: "The filter uses group labels (condition) and keeps features detected in at least one group, but the consequence for the downstream test is neither documented nor accounted for. See 2."
    - criterion: FLT-PRV-RECORD
      verdict: "✓"
      reason: "Every removed protein is recorded in a returned table with the rule that removed it, and the removed features are recoverable from the raw object. See 3."
    - criterion: FLT-STD-TEST
      verdict: "✗"
      reason: "Filters are tested against known results and all-missing rows, but there is no zero-length/empty-input test. See 4."
  features:
    - label: filter by q-value or score
      status: "not found"
    - label: filter by number of peptides per protein
      status: "not found"
    - label: filter by detection count across all samples
      status: "not found"
    - label: filter by detection count per group
      status: "found"
      implementation: "filter_se_missing() (and the percent_missing argument of run_proteomics_pipeline())"
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L135-L142"
      documentation: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/filter_se_missing.Rd#L34-L57"
  new_features: []
  defects:
    - summary: "The removal 'reason' string in filter_se_missing() spans two physical lines, embedding a literal newline and indentation into the recorded reason text."
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L154-L158"
    - summary: "The run_proteomics_pipeline() man page summarises the missingness filter as removing features 'not sufficiently observed across samples/conditions', which is less precise than the documented per-condition 'at least one condition' rule in filter_se_missing()."
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/run_proteomics_pipeline.Rd#L164-L166"
  not_run:
    - "The tool's code was not executed, so the resulting value of the multi-line sprintf() 'reason' string was not observed at runtime; it is reported from reading the source."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: proteinbatcher
> Part: filtering
> Components, each to be cloned at the given version:
> - ProteinBatcher: https://github.com/bioc/ProteinBatcher at ffbf19397bf870f036fd6920889c236a320c6e35
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from the local plugin `<repository>/skills/qpda-review` (no repository URL recorded).

# Method

- Components cloned: ProteinBatcher at `ffbf19397bf870f036fd6920889c236a320c6e35` (from https://github.com/bioc/ProteinBatcher).
- Commands run, verbatim, with their exit status:
  - `git init -q src/ProteinBatcher && git -C src/ProteinBatcher fetch -q --depth 1 https://github.com/bioc/ProteinBatcher ffbf19397bf870f036fd6920889c236a320c6e35 && git -C src/ProteinBatcher checkout -q --detach FETCH_HEAD && git -C src/ProteinBatcher rev-parse HEAD` — exit 0, printed `ffbf19397bf870f036fd6920889c236a320c6e35`.
  - Read-only inspection: `ls -la`, `find`, `grep -rn`, `nl -ba`, `sed -n`, `head`. All exit 0.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

ProteinBatcher offers a single filtering step, `filter_se_missing()`, which removes protein rows that do not meet a per-condition non-missing proportion threshold within at least one experimental condition. This maps to the "filter by detection count per group" feature; no q-value/score filtering, no peptide-count-per-protein filtering, and no across-all-samples detection-count filtering are offered. The filter is well documented and records removed proteins with the rule, but it is group-aware without documenting or accounting for the consequence on the downstream test, and its edge-case test coverage omits the zero-length/empty-input case.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| FLT-STD-DOC | ✓ | The filter's rule is documented and its statistical terms are defined; it is a generic missingness rule, not a published method, so no primary reference is required. See 1. |
| FLT-UNB-LABELS | ✗ | The filter uses group labels (condition) and keeps features detected in at least one group, but the consequence for the downstream test is neither documented nor accounted for. See 2. |
| FLT-PRV-RECORD | ✓ | Every removed protein is recorded in a returned table with the rule that removed it, and the removed features are recoverable from the raw object. See 3. |
| FLT-STD-TEST | ✗ | Filters are tested against known results and all-missing rows, but there is no zero-length/empty-input test. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| filter by q-value or score | not found | |
| filter by number of peptides per protein | not found | |
| filter by detection count across all samples | not found | |
| filter by detection count per group | found | [filter_se_missing()](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L135-L142), [documentation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/filter_se_missing.Rd#L34-L57) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| (none) | |

# Details

## 1. FLT-STD-DOC: The filter is documented with its rule and defined terminology

`filter_se_missing()` is the only filter in the package. Its roxygen block describes the exact rule — for every distinct `condition` in `colData(se)$condition`, compute the per-condition proportion of non-missing values and keep a protein if that proportion is `>= percentage / 100` in at least one condition — and defines the terms used (`missingness`, `condition`, `percentage`) in the `@param`, `@details` and `@section Notes` blocks. The man page mirrors this precisely, including the `[0, 100]` range for `percentage` and the edge behaviour at 0 and 100.

- [R/Step1_Filter_Imputation.R rule and terms](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L1-L43)
- [man/filter_se_missing.Rd](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/filter_se_missing.Rd#L7-L57)

This filter is a generic missingness proportion rule rather than the implementation of a specific published method, so the primary-reference clause of G1.0 ("where it implements a published method") is not triggered. I found no DOI or literature citation anywhere in the package (README, DESCRIPTION, vignette, NEWS), so the package as a whole does not list a primary reference for the methods it orchestrates (e.g. limma); this is noted as an observation but does not fail the filter-documentation criterion because the filter itself is not a published method.

## 2. FLT-UNB-LABELS: Group labels enter the filter but the consequence is not documented or accounted for

`filter_se_missing()` takes `colData(se)$condition` as its grouping variable. It loops over each distinct condition, computes `rowMeans(!is.na(sub))` for the samples of that condition, and keeps a protein if the proportion is `>= min_prop` in at least one condition. This is the "detection in at least one group" case the criterion names: group labels (condition) are used to decide which proteins survive.

- [Group loop and keep rule](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L119-L142)
- [Documented per-condition rule](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/filter_se_missing.Rd#L34-L57)

The documentation explains the per-condition rule but never states the consequence for the downstream differential-abundance test (for example, that features kept because they are observed in only one group can bias the contrast estimate), and I found no independent filtering or other mechanism that accounts for it. A search for "independent filter", "bias", "consequence", "conservative" and related terms across `R/`, `man/`, `vignettes/` and `README.md` returned no such discussion. The pipeline then feeds the filtered object straight into `impute_se()` and `test_limma_customized()` without any post-filter adjustment.

- [Filter is called directly before imputation/testing](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L291-L299)

## 3. FLT-PRV-RECORD: Removed proteins are recorded with the rule and are recoverable

`filter_se_missing()` returns a `removed` data.frame with columns `protein_id`, `gene_name` and `reason`. The `reason` column is built from a `sprintf()` that names the rule — "Failed per-condition non-missing threshold: >= <min_prop> within any condition" — so each removed protein carries the rule that removed it.

- [removed table construction](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L143-L160)
- [documented return value](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/filter_se_missing.Rd#L29-L36)

In the pipeline the same table is written to disk as `<experiment>_filtered_out_proteins.csv`, so the removed proteins and their rule are persisted.

- [.pp_write_filtered writes the removed table](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L244-L248)
- [written in the wrapper](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L291-L293)

The removed proteins are recoverable: `run_proteomics_pipeline()` returns `se_raw` (the imported, unfiltered `SummarizedExperiment`) together with the `removed` table, so a removed protein's full per-sample values remain available.

- [se_raw returned alongside removed](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L365-L368)

## 4. FLT-STD-TEST: Known results and all-missing rows are tested, but not empty input

`tests/testthat/test-filter_se_missing.R` covers the filter in three test blocks. The first validates inputs (non-`SummarizedExperiment`, non-numeric or non-scalar `percentage`, out-of-range percentage, missing `condition` column, non-numeric assay). The second builds a small matrix with an all-missing row and asserts the exact retained/dropped sets at 50% and 60% thresholds, which is a correctness test against known results (G5.4) and covers an all-`NA` row (G5.8c). The third exercises the removed-table annotations when `rowData` lacks the optional fields, again using an all-missing row.

- [Input-validation tests](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-filter_se_missing.R#L1-L33)
- [Known-result and all-missing-row test](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-filter_se_missing.R#L35-L72)
- [Removed-annotation test with all-missing row](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-filter_se_missing.R#L74-L87)

The end-to-end pipeline test only checks a sanity invariant (`nrow(se_filt) <= nrow(se_raw)`) rather than known filter results or empty input. There is no zero-length/empty-input test for `filter_se_missing()` (G5.8a). Because the criterion explicitly names empty input and the edge-case coverage is incomplete, the criterion is not fully met.

- [Pipeline filtering sanity check (no empty-input case)](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-run_proteomics_pipeline.R#L67-L69)

# Defects noticed

- The removal `reason` string in `filter_se_missing()` is written across two physical source lines (`"Failed ... within` then `any condition"`), so the recorded reason text embeds a literal newline and leading indentation rather than a clean sentence. [R/Step1_Filter_Imputation.R](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L154-L158)
- The `run_proteomics_pipeline()` man page describes the filter as removing features "not sufficiently observed across samples/conditions", which is a less precise summary than the actual documented per-condition "at least one condition" rule in `filter_se_missing()`. [man/run_proteomics_pipeline.Rd](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/run_proteomics_pipeline.Rd#L164-L166)

# Not run

- The tool's code was not executed, so the runtime value of the multi-line `sprintf()` `reason` string was not observed; it is reported from reading the source.
- Nothing was installed and no tests were run, so no claim is made about whether the package builds or the filter behaves correctly at runtime.
