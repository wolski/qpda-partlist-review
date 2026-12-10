---
title: "proteinbatcher — filtering: adversary review"
author: "wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteinbatcher
  part: filtering
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: FLT-STD-DOC
      outcome: "confirmed"
      reason: "The rule, terms and edge behaviour are documented in the roxygen block and man page, and the filter is a generic missingness rule, so no primary reference is required. See 1."
    - criterion: FLT-UNB-LABELS
      outcome: "confirmed"
      reason: "The filter groups by colData(se)$condition and keeps features detected in at least one condition, and no consequence for the downstream test is documented or accounted for anywhere. See 2."
    - criterion: FLT-PRV-RECORD
      outcome: "confirmed"
      reason: "The returned removed table records protein_id, gene_name and reason; the pipeline writes it to CSV and returns se_raw unfiltered. See 3."
    - criterion: FLT-STD-TEST
      outcome: "confirmed"
      reason: "The test file asserts known retained/dropped sets and all-missing rows, but no zero-length/empty-input test exists anywhere in tests/testthat/. See 4."
  feature_checks:
    - label: filter by detection count per group
      outcome: "confirmed"
      reason: "filter_se_missing() keeps proteins according to a non-missing detection proportion computed within each condition, and the cited evidence and man page show exactly this. See 5."
  not_run:
    - "The tool's code and tests were not executed (skill ground rule), so runtime behaviour, including the multi-line sprintf() reason string, was verified only by reading the source."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: proteinbatcher
> Part: filtering
> Components, each to be cloned at the given version:
> - ProteinBatcher: https://github.com/bioc/ProteinBatcher at ffbf19397bf870f036fd6920889c236a320c6e35
>
> Inputs in ./input/: report.md (the review), session.jsonl (the session that produced it), prompt_check.txt (result of the mechanical prompt check).
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: ProteinBatcher at `ffbf19397bf870f036fd6920889c236a320c6e35` (from https://github.com/bioc/ProteinBatcher)
- Session read: the session (pi JSONL) shows the reviewer read the qpda-review skill files and standards, cloned the repo, and then only read or grep-ed `R/Step1_Filter_Imputation.R`, `R/Step6_Wrapper_Workflow.R`, `R/Wrapper_Imputation_helpers.R`, `R/MzTab_reader.R`, `man/filter_se_missing.Rd`, `man/run_proteomics_pipeline.Rd`, `tests/testthat/test-filter_se_missing.R`, `tests/testthat/test-run_proteomics_pipeline.R` (lines 55-90), `vignettes/Vignette.Rmd`, `README.md`, `DESCRIPTION`, `NEWS.md`, plus grep searches for q-value/score/peptide/filter terms, DOIs/citations, and "independent filter/bias/consequence" terms, and `cat -A`/`cat -e` on lines 154-158 of the filter source. Every evidence link cited by the report falls inside a range the session shows was opened. Nothing of the tool was installed or executed.
- Prompt check: "passed: the session's first user message equals the rendered prompt"

# Headline

All four verdicts are confirmed and the one found feature is confirmed; no false feature claims were found. The reviewer's session shows only read-only inspection of the pinned clone, every cited evidence range shows the claimed code, and my own independent searches reproduced the report's negative claims (no primary reference, no documentation of the group-label consequence, no empty-input test). One minor inaccuracy was noted: the report says the first test block validates a non-numeric assay, but the test only constructs the offending object without an assertion; this does not change any verdict.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| FLT-STD-DOC | ✓ | confirmed | Rule, terminology and edge behaviour documented; generic missingness rule, not a published method. See 1. |
| FLT-UNB-LABELS | ✗ | confirmed | Group labels used ("at least one condition" rule); no documented or implemented consequence handling. See 2. |
| FLT-PRV-RECORD | ✓ | confirmed | `removed` table with reason returned, written to CSV, and `se_raw` returned unfiltered. See 3. |
| FLT-STD-TEST | ✗ | confirmed | Known-result and all-NA tests exist; no zero-length/empty-input test anywhere in the test suite. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| filter by detection count per group | confirmed | `filter_se_missing()` computes the non-missing detection proportion within each condition and keeps proteins meeting the threshold in at least one; cited code and man page show this. See 5. |

# Details

## 1. FLT-STD-DOC: filter rule and terminology are documented

The roxygen block at [R/Step1_Filter_Imputation.R L1-L46](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L1-L46) states the exact rule (per-condition `rowMeans(!is.na(...))`, keep if `>= percentage/100` in any condition) and defines `percentage`, the condition requirement and the edge behaviour at 0 and 100; [man/filter_se_missing.Rd L33-L59](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/filter_se_missing.Rd#L33-L59) mirrors it. The criterion requires a primary reference only "where it implements a published method"; my own grep for DOI/PMID/"et al." patterns across README, DESCRIPTION, NEWS and vignettes returned nothing, consistent with the report, and a per-condition non-missing proportion rule is not a named published method. Verdict ✓ stands.

## 2. FLT-UNB-LABELS: group labels used, consequence not documented or accounted for

The grouping loop at [R/Step1_Filter_Imputation.R L134-L142](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L134-L142) is exactly the "detection in at least one group" case the criterion names, so the criterion's second clause applies and both conditions (documented consequence AND accounting) must hold. My own grep for "independent filter", "bias", "consequence", "conservative", "at least one condition/group" across `R/`, `man/`, `vignettes/` and README found only the rule description itself and an unrelated "sex-/batch-bias" mention in the deregulogram plot docs; the only "bias" hit is [R/Step5_Deregulogram.R L6](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step5_Deregulogram.R#L6), about plot magnitude, not the filter. The pipeline at [R/Step6_Wrapper_Workflow.R L291-L299](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L291-L299) feeds `filt$se_filt` straight into `impute_se()` then `test_limma_customized()` with no post-filter adjustment. Verdict ✗ stands.

## 3. FLT-PRV-RECORD: removed features recorded with the rule and recoverable

The `removed` data.frame is built at [R/Step1_Filter_Imputation.R L143-L160](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L143-L160) with columns `protein_id`, `gene_name` and `reason` (the rule named via `sprintf`), and documented at [man/filter_se_missing.Rd L25-L32](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/filter_se_missing.Rd#L25-L32). The pipeline writes it via [.pp_write_filtered](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L244-L249) (called at [Step6_Wrapper_Workflow.R L293](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L293)) and returns the unfiltered `se_raw` alongside `removed` at [Step6_Wrapper_Workflow.R L364-L370](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L364-L370). The multi-line `reason` string the report lists as a defect is real (the `sprintf` format string spans L154-L158 with an embedded newline) but does not defeat the criterion, which only requires that the rule be recorded. Verdict ✓ stands; the report correctly routed the string defect to its Defects noticed list.

## 4. FLT-STD-TEST: known-result and all-NA tests, but no empty-input test

[tests/testthat/test-filter_se_missing.R](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-filter_se_missing.R#L35-L72) asserts exact retained/dropped sets at 50% and 60% thresholds including an all-`NA` row (G5.4, G5.8c), and the annotation-safety block at L74-L87 also uses an all-missing row. My own grep for zero-length/empty cases across `tests/testthat/` found empty-input tests only for `.pp_export_volcano_tables` and `.pp_organize_effects`, none for `filter_se_missing`; the pipeline test only checks `nrow(se_filt) <= nrow(se_raw)` at [test-run_proteomics_pipeline.R L67-L69](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-run_proteomics_pipeline.R#L67-L69). G5.8a is unmet, so the criterion's "tested against known results and edge cases (empty input, all-missing rows)" is not fully met and ✗ stands. One minor inaccuracy in the report, which does not change the verdict: the first test block constructs a character-assay object `se_chr` at L29-L32 but never asserts an error on it, so "non-numeric assay" is set up rather than tested.

## 5. Feature "filter by detection count per group": implemented as labelled

The implementation exists: the loop at [R/Step1_Filter_Imputation.R L135-L142](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L135-L142) computes `rowMeans(!is.na(sub))` per condition and keeps a protein if the proportion meets `min_prop` in any condition — a detection count computed within experimental groups, matching the part-list row's scope. The `percent_missing` argument of `run_proteomics_pipeline()` feeds it at [Step6_Wrapper_Workflow.R L292](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L292). The cited documentation [man/filter_se_missing.Rd L33-L57](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/filter_se_missing.Rd#L33-L57) describes the same rule. Not a duplicate of the "detection count across all samples" row, since the count here is per group. Confirmed.

# Not run

- The tool's code and tests were not executed (skill ground rule forbids it), so runtime behaviour — including the multi-line `sprintf()` reason string and the filter's behaviour on an empty `SummarizedExperiment` — was verified only by reading the source at the pinned commit.