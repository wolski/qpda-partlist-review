---
title: "proteinbatcher — filtering: AI-assisted part review"
author: "unattended qpda review run (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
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
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: FLT-STD-DOC
      verdict: "✗"
      reason: "The filter rule is documented precisely, but no primary literature reference is listed anywhere in the package (G1.0). See 1."
    - criterion: FLT-UNB-LABELS
      verdict: "✗"
      reason: "The filter uses group labels (kept if the detection threshold is met in any one condition), but no documentation states the consequence for the downstream test or accounts for it. See 2."
    - criterion: FLT-PRV-RECORD
      verdict: "✗"
      reason: "Removed features are recorded with the rule and exported, but identifiers degrade to NA when rowData lacks annotations and removed rows/values are not kept by the filter function itself. See 3."
    - criterion: FLT-STD-TEST
      verdict: "✗"
      reason: "Correctness and all-missing-row tests exist, but there is no test for empty (zero-length) input and the unsupported-type test asserts nothing. See 4."
  features:
    - label: "filter by q-value or score"
      status: "not found"
    - label: "filter by number of peptides per protein"
      status: "not found"
    - label: "filter by detection count across all samples"
      status: "not found"
    - label: "filter by detection count per group"
      status: "found"
      implementation: "filter_se_missing(se, percentage); pipeline entry point run_proteomics_pipeline(..., percent_missing = ...)"
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L99-L164"
      documentation: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/filter_se_missing.Rd#L33-L59"
  new_features: []
  defects:
    - summary: "run_proteomics_pipeline documents the filter as removing features 'not sufficiently observed across samples/conditions', but the only filter implementation is per-condition (requires a condition column; keeps a protein if the threshold is met in any one condition), with no across-all-samples option."
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L35-L37"
    - summary: "A test block titled 'assay must be numeric' builds a non-numeric-assay SummarizedExperiment but contains no expectation, so the documented numeric-assay check is untested."
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-filter_se_missing.R#L28-L33"
  not_run:
    - "none"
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

qpda-review, from local plugin at <repository>/skills/qpda-review.

# Method

- Components cloned: ProteinBatcher at ffbf19397bf870f036fd6920889c236a320c6e35
- Commands run, verbatim, with their exit status:
  - `git init -q src/ProteinBatcher && git -C src/ProteinBatcher fetch -q --depth 1 https://github.com/bioc/ProteinBatcher ffbf19397bf870f036fd6920889c236a320c6e35 && git -C src/ProteinBatcher checkout -q --detach FETCH_HEAD && git -C src/ProteinBatcher rev-parse HEAD` — exit 0
  - `ls src/ProteinBatcher && cat src/ProteinBatcher/README.md | head -100` — exit 0
  - `ls src/ProteinBatcher/R src/ProteinBatcher/man src/ProteinBatcher/vignettes src/ProteinBatcher/tests src/ProteinBatcher/tests/*` — exit 0
  - `grep -rn -i "filter" src/ProteinBatcher/R src/ProteinBatcher/man src/ProteinBatcher/vignettes src/ProteinBatcher/README.md | grep -v -i "filter_se_missing"` — exit 0
  - `grep -rn -i "peptide\|score\|q-value\|qvalue\|PEP" src/ProteinBatcher/R` — exit 0
  - `grep -rn "readQuantTable\|MzTab\|function(" src/ProteinBatcher/R/MzTab_reader.R` — exit 0
  - `nl -ba src/ProteinBatcher/R/Step6_Wrapper_Workflow.R | sed -n '120,320p'` — exit 0
  - `nl -ba src/ProteinBatcher/R/Step6_Wrapper_Workflow.R | sed -n '1,60p'; grep -n -i "filter" src/ProteinBatcher/NEWS.md` — exit 1 (grep found no "filter" in NEWS.md)
  - `grep -rn "filter_se_missing\|percent_missing\|removed" src/ProteinBatcher/tests/testthat/*.R | grep -v test-filter_se_missing` — exit 0
  - `nl -ba src/ProteinBatcher/R/Step1_Filter_Imputation.R | sed -n '108,180p'` — exit 0
  - `grep -rn -i "independent filter\|bias\|consequence\|censor" src/ProteinBatcher/R src/ProteinBatcher/man src/ProteinBatcher/vignettes src/ProteinBatcher/README.md` — exit 0
  - `nl -ba src/ProteinBatcher/tests/testthat/test-filter_se_missing.R | sed -n '1,90p'` — exit 0
  - `nl -ba src/ProteinBatcher/man/filter_se_missing.Rd | sed -n '1,60p'` — exit 0
  - `nl -ba src/ProteinBatcher/vignettes/Vignette.Rmd | sed -n '160,330p'` — exit 0
  - `grep -rn -i "reference\|doi\|http\|cite\|paper\|pmid" src/ProteinBatcher/vignettes/Vignette.Rmd src/ProteinBatcher/README.md src/ProteinBatcher/NEWS.md src/ProteinBatcher/DESCRIPTION` — exit 0
  - `grep -rn -i "literature\|et al\.\|doi\|citation\|primary reference\|References" src/ProteinBatcher/README.md src/ProteinBatcher/NEWS.md src/ProteinBatcher/DESCRIPTION src/ProteinBatcher/vignettes/Vignette.Rmd src/ProteinBatcher/man/filter_se_missing.Rd` — exit 1 (no matches)
  - `nl -ba src/ProteinBatcher/R/test_limma_helpers.R | sed -n '85,130p'` — exit 0
  - `nl -ba src/ProteinBatcher/R/Wrapper_Imputation_helpers.R | sed -n '273,300p'; nl -ba src/ProteinBatcher/README.md | sed -n '33,42p'` — exit 0
  - `nl -ba src/ProteinBatcher/R/Wrapper_Imputation_helpers.R | sed -n '230,270p'` — exit 0
  - `grep -rn "readQuantTable" src/ProteinBatcher/R` — exit 0
  - `nl -ba src/ProteinBatcher/tests/testthat/test-run_proteomics_pipeline.R | sed -n '55,75p'` — exit 0
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

ProteinBatcher's filtering part consists of a single rule: `filter_se_missing()` keeps a protein when the proportion of non-missing intensities meets a threshold (`percentage`, default 50) within **at least one condition**, and it is wired into `run_proteomics_pipeline()` via `percent_missing`. The rule is documented precisely (formula, edge cases, man page, vignette) and removed proteins are listed with a reason string and exported as CSV, but the package cites no primary literature reference anywhere, never discusses the consequence of its group-aware filtering for the downstream limma test, lets removed-feature identifiers degrade to `NA` when rowData lacks annotations, and has no empty-input test. All four criteria are judged ✗ on those specific gaps.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| FLT-STD-DOC | ✗ | Rule documented precisely (G1.3 met); no primary reference listed anywhere in the package (G1.0 gap). See 1. |
| FLT-UNB-LABELS | ✗ | Filter uses condition labels; consequence for the test is neither documented nor accounted for. See 2. |
| FLT-PRV-RECORD | ✗ | Removals recorded with rule and exported, but IDs can be NA and removed rows/values are not kept by the function. See 3. |
| FLT-STD-TEST | ✗ | Correctness and all-missing-row tests exist; no empty-input test and one incomplete test block. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| filter by q-value or score | not found | |
| filter by number of peptides per protein | not found | |
| filter by detection count across all samples | not found | |
| filter by detection count per group | found | [filter_se_missing(se, percentage)](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L99-L164), via [run_proteomics_pipeline(percent_missing = ...)](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L291-L293), [documentation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/filter_se_missing.Rd#L33-L59) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| none | |

# Details

## 1. FLT-STD-DOC: filter rule documented, but no primary reference

The filtering part of ProteinBatcher offers exactly one filter. Its rule is documented unusually precisely: the roxygen header and generated man page state the exact computation (`rowMeans(!is.na(X[, condition == cn]))` per condition, keep if `>= percentage / 100` for any condition), the meaning of `percentage`, the treatment of `NA` condition labels, and the behaviour at `percentage = 0` and `percentage = 100`. The vignette describes `percent_missing` as the filtering threshold and the exported CSV of removed proteins. On G1.3 (terminology clarified and unambiguously defined) the documentation is sound.

However, the criterion cites G1.0 ("Statistical software should list at least one primary reference from published academic literature"), and a search of README, NEWS, DESCRIPTION, the vignette and the filter's man page found no literature reference of any kind — no DOI, no citation, no reference list; the only external link in the vignette is to the Bioconductor package page of msqrob2 as a related tool. The per-condition missingness filter is a heuristic rather than a named published method, so the criterion's conditional clause ("where it implements a published method") arguably does not trigger, but the cited standard G1.0 is not met anywhere in the package, and the filter itself cites no literature. Verdict: ✗, with the G1.3 half met and the G1.0 half (no primary reference) as the specific gap.

- [filter_se_missing roxygen documentation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L1-L17)
- [man/filter_se_missing.Rd rule and edge-case notes](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/filter_se_missing.Rd#L33-L59)
- [vignette: percent_missing parameter](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L171-L188)
- [DESCRIPTION (no literature reference; only repository URLs)](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/DESCRIPTION#L19-L20)

## 2. FLT-UNB-LABELS: group-aware filter, consequence for the test not addressed

`filter_se_missing()` reads `colData(se)$condition` and computes the observed-value proportion within each condition, keeping a protein if it meets the threshold in **at least one** condition ([Step1_Filter_Imputation.R L110-L142](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L110-L142)). This is exactly the "detection in at least one group" pattern the criterion names: group labels enter the filter before testing.

The criterion then requires that the tool documents the consequence for the test and accounts for it (e.g. independent filtering). I found no such statement: the documentation of `filter_se_missing`, `run_proteomics_pipeline` and the vignette describe the filter only as ensuring "proteins are not uniformly sparse across all conditions", and a search of the repository for "independent filter", "bias", "consequence" and related terms around the filter/testing steps returned nothing about the filter's effect on the limma test. The downstream safeguard that does exist — recomputing BH-adjusted p-values after excluding proteins imputed as LDV in both groups of a contrast ([test_limma_helpers.R L97-L124](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L97-L124)) — addresses left-censored imputation, not the group-aware filtering step. Verdict: ✗.

## 3. FLT-PRV-RECORD: removals recorded with the rule, but identifiers can be NA and removed values are not kept

What is met: every removed protein is recorded with the rule that removed it — the `removed` data frame carries a `reason` string embedding the threshold ("Failed per-condition non-missing threshold: >= X within any condition") — and in the pipeline this table is written to `<experiment>_filtered_out_proteins.csv` and the full raw object `se_raw` is returned alongside `se_filt`, so removals can in principle be re-derived from the raw data ([Step1_Filter_Imputation.R L145-L163](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L145-L163), [Wrapper_Imputation_helpers.R L244-L249](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L244-L249), [Step6_Wrapper_Workflow.R L291-L293](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L291-L293), [vignette L293-L301](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L293-L301)).

What is not met: (a) when `rowData` lacks `Protein.Names`/`Genes`, `protein_id`/`gene_name` are filled with `NA_character_` — documented and asserted in a test — so removed features are not necessarily identifiable from the record; and (b) `filter_se_missing()` itself returns only the retained `se_filt` plus the metadata table; the removed rows (their intensities and full rowData) are not returned or stored anywhere by the function, so recovery outside the pipeline wrapper relies on re-deriving them from the input. Half met: ✗, with the specific gaps as named.

- [removed-table construction with NA fallback](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L143-L163)
- [test asserting the NA fallback](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-filter_se_missing.R#L74-L87)
- [.pp_write_filtered CSV export](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L242-L249)

## 4. FLT-STD-TEST: correctness and all-missing-row tests present; empty-input test absent

`tests/testthat/test-filter_se_missing.R` tests: input validation errors for wrong class, non-scalar/NA/out-of-range `percentage`, and missing `condition` column (G5.2-style); the per-condition keep/drop logic against hand-computed expectations at 50% and 60% on a 3×4 toy matrix (G5.4a-style trivial-case correctness); removal of an all-missing row, both at 50% and at 100% (G5.8c met); and the NA-annotation fallback ([test-filter_se_missing.R L1-L87](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-filter_se_missing.R#L1-L87)). The pipeline test additionally checks `nrow(se_filt) <= nrow(se_raw)` and that `removed` is a data frame ([test-run_proteomics_pipeline.R L67-L69](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-run_proteomics_pipeline.R#L67-L69)).

Gaps against the cited standards: G5.8a (zero-length data) — no test feeds an empty (0-row) SummarizedExperiment to the filter; and the test block commented "assay must be numeric" (L28-L33) constructs a non-numeric-assay object but contains no expectation, so the documented numeric-assay check ([Step1_Filter_Imputation.R L116-L118](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L116-L118)) is not demonstrated by any test. Half met: ✗, with the empty-input gap and the unasserted type check named.

- [full filter test file](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-filter_se_missing.R#L1-L87)
- [incomplete numeric-assay test block (no expectation)](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-filter_se_missing.R#L28-L33)
- [numeric-assay check in the implementation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L114-L118)

### Feature-row searches (for the "not found" rows)

- **filter by q-value or score**: searched all of `R/`, `man/`, `vignettes/`, README and NEWS for score/PEP/q-value filtering. The readers (`readQuantTable` in [Wrapper_Imputation_helpers.R L273-L300](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L273-L300) and `MzTab_reader.R`) only reshape the quantification matrix and drop columns such as `Precursor.Id`; no identification-score or q-value threshold is applied anywhere. Not found.
- **filter by number of peptides per protein**: no code or documentation references a peptide-count criterion (the only "peptide" hit in `R/` is a quantification-level validity check). Not found.
- **filter by detection count across all samples**: the only filter requires `colData(se)$condition` and computes detection within each condition, keeping a protein if any condition passes; there is no option to filter on detection across all samples pooled, and `run_proteomics_pipeline()` exposes no such option. Not found.

# Defects noticed

- `run_proteomics_pipeline()` documents the missingness filter as removing features "not sufficiently observed across samples/conditions according to `percent_missing`" ([Step6_Wrapper_Workflow.R L35-L37](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L35-L37)), but the only implementation is per-condition and requires a `condition` column: a protein is kept if the threshold is met in **any one** condition ([Step1_Filter_Imputation.R L110-L142](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L110-L142)); no across-all-samples filtering exists. The wrapper documentation overstates the scope of the implemented rule. (Verdicts were kept on the implemented, precisely documented behaviour of `filter_se_missing`.)
- The test block commented "assay must be numeric" builds a non-numeric-assay SummarizedExperiment but asserts nothing ([test-filter_se_missing.R L28-L33](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-filter_se_missing.R#L28-L33)), so the documented check at [Step1_Filter_Imputation.R L116-L118](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L116-L118) is untested.

# Not run

- none — every criterion and feature row could be checked by reading documentation, source and tests at the pinned commit; per the skill, no code was installed or executed.