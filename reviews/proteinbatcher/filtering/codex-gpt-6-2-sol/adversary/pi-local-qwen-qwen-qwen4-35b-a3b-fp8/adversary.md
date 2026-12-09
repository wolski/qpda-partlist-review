---
title: "proteinbatcher — Filtering: adversary review"
author: "Qwen (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteinbatcher
  part: filtering
  reviewed_report:
    harness: Codex (version unavailable)
    model: GPT-6
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: FLT-STD-DOC
      outcome: "confirmed"
      reason: "The pipeline help describes percent_missing only as a missingness threshold and never states the retention rule; all cited lines say what the report says. See 1."
    - criterion: FLT-UNB-LABELS
      outcome: "confirmed"
      reason: "The filter is group-aware and neither the documentation nor the testing path documents or accounts for the consequence. See 2."
    - criterion: FLT-PRV-RECORD
      outcome: "confirmed"
      reason: "The removed table has optional identifiers only, carries no discarded assay values, and the standalone return drops the removed rows. See 3."
    - criterion: FLT-STD-TEST
      outcome: "confirmed"
      reason: "Tests cover fixed expected removals and an all-missing row, but no empty assay reaches filter_se_missing in any test. See 4."
  feature_checks:
    - label: filter by detection count per group
      outcome: "confirmed"
      reason: "filter_se_missing(percentage) and run_proteomics_pipeline(percent_missing) exist at the pinned commit, the cited lines show per-condition detection, and the Rd documents the rule. See 5."
  not_run:
    - "Runtime behaviour and test outcomes were not executed, per the skill; all evidence is source-traced."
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

# Method

- Components cloned: ProteinBatcher at `ffbf19397bf870f036fd6920889c236a320c6e35`
- Session read: the session is a Codex session whose tool calls show it cloned the repository at the pinned SHA and then read, with `nl -ba`/`rg`, exactly these files: `R/Step1_Filter_Imputation.R`, `R/Step6_Wrapper_Workflow.R`, `tests/testthat/test-filter_se_missing.R`, `tests/testthat/test-run_proteomics_pipeline.R`, `R/Wrapper_Imputation_helpers.R`, `man/filter_se_missing.Rd`, `man/run_proteomics_pipeline.Rd`, `R/MzTab_reader.R`, `R/test_limma_helpers.R`, `vignettes/Vignette.Rmd`, `NAMESPACE`, plus the skill's part list and standards. Nothing of the tool was installed or executed; no evidence link in the report was left unopened. A grep of the repository for instruction text aimed at reviewers or AI agents found nothing.
- Prompt check: "passed: the session's first user message equals the rendered prompt"

# Headline

All four verdicts in the report are confirmed and the one found feature is confirmed; no verdict is disputed and there are no false feature claims. Every cited evidence range was opened by the review session and shows exactly the code the report describes. The session shows no execution of the tool's code, and no injection text was found in the repository.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| FLT-STD-DOC | ✗ | confirmed | The pipeline help calls `percent_missing` a "missingness threshold" without stating that it is a minimum per-condition non-missing proportion; the cited lines say what the report claims. See 1. |
| FLT-UNB-LABELS | ✗ | confirmed | The filter uses `colData(se)$condition`, and neither the help nor the testing path documents or accounts for the label-based selection. See 2. |
| FLT-PRV-RECORD | ✗ | confirmed | The removal table has only optional `protein_id`/`gene_name` and a rounded reason string; the discarded assay rows are not returned by the standalone function. See 3. |
| FLT-STD-TEST | ✗ | confirmed | No test exercises a zero-length or empty assay through `filter_se_missing`; empty-input tests exist only for the volcano export helper. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| filter by detection count per group | confirmed | `filter_se_missing(percentage)` exists and is exported; it keeps proteins by detection proportion within each condition, matching the row's scope, and is documented in the Rd. See 5. |

# Details

## 1. FLT-STD-DOC: threshold documentation

The report says the standalone help defines the rule while the pipeline help leaves the threshold direction ambiguous. Verified: `man/filter_se_missing.Rd` L20-L23 and L43-L49 state the rule exactly as the report describes (non-missing proportion per condition, retained if `>= percentage / 100` in any condition), and the cited range L19-L49 covers it. `R/Step6_Wrapper_Workflow.R` L134-L135 says only "Missingness threshold used for filtering (percentage, e.g. 50)", and the wrapper forwards the value directly as `percentage` at L292. The generated `man/run_proteomics_pipeline.Rd` adds only "removes features not sufficiently observed across samples/conditions according to `percent_missing`", still without direction. One point in the report's favour that the reviewer noted the other way: the standalone documentation is complete, so ✗ rests on the pipeline entry point's ambiguity — a defensible reading of "each filter is documented with its rule" given the pipeline is the primary documented entry point and the parameter name (`percent_missing`) points opposite to the implemented meaning (retention minimum). No published filtering method is claimed, so G1.0 is not engaged. Verdict confirmed.

- [filter_se_missing.Rd L19-L49](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/filter_se_missing.Rd#L19-L49)
- [percent_missing description](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L134-L135)
- [Forwarding to the filter](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L292)

## 2. FLT-UNB-LABELS: condition labels in filtering

Verified: `R/Step1_Filter_Imputation.R` L120-L141 reads `colData(se)$condition`, excludes NA labels with a message, and computes `rowMeans(!is.na(sub))` per condition, keeping a protein if it meets the threshold in any condition. The Rd (L33-L49) explains the sparsity rationale but says nothing about consequences for the statistical test, and no independent filtering or adjustment for the earlier missingness selection exists. `R/test_limma_helpers.R` L100-L124 shows the contrast helper applying BH after an LDV-based exclusion only (`keep <- !(m1 == "ldv" & m2 == "ldv")`), separate from the missingness filter, as the report claims. The session shows the reviewer opened all four cited files. Verdict confirmed.

- [Condition-aware selection](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L129-L144)
- [Contrast adjustment](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L119-L124)

## 3. FLT-PRV-RECORD: recovery of removed proteins

Verified: `R/Step1_Filter_Imputation.R` L146-L160 builds the removed table from optional `rowData` fields (`Protein.Names`, `Genes`, else `NA_character_`) plus a reason string with the threshold rounded to two decimals as a proportion; there is no row index or guaranteed identifier. L162-L163 return only `se_filt` and `removed`; the constructed `se_removed` (L144) is not returned, so the standalone function discards the removed assay values. In the pipeline, `R/Step6_Wrapper_Workflow.R` L364-L370 returns `se_raw` alongside `se_filt` and `removed`, and `R/Wrapper_Imputation_helpers.R` L244-L248 writes the removal table to CSV, as the report describes. The evidence supports the stated gaps against "recorded with the rule that removed it and can be recovered". Verdict confirmed.

- [Removed table construction](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L143-L163)
- [Pipeline return value](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L361-L370)
- [CSV writer](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L242-L248)

## 4. FLT-STD-TEST: correctness and edge-case tests

Verified: `tests/testthat/test-filter_se_missing.R` (87 lines, as cited) validates inputs, asserts fixed expected results at 50% and 60% (`nrow` 2 and 1, removed ids P2/P3), includes an all-missing row (row 3, dropped always), and checks safe filling of missing annotations — all matching the report. `tests/testthat/test-run_proteomics_pipeline.R` L56-L69 checks output structure and `nrow(res$se_filt) <= nrow(res$se_raw)`, not exact filter results. A search of the whole tests directory for empty/zero-length data finds such tests only in `test-.pp_export_volcano_tables.R` (the export helper), never for `filter_se_missing`; G5.8a (zero-length data) is therefore untested through the filter while G5.8c (all-missing rows) is covered. Verdict confirmed.

- [Filter tests](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-filter_se_missing.R#L35-L72)
- [Pipeline filtering assertions](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-run_proteomics_pipeline.R#L56-L69)

## 5. Feature "filter by detection count per group"

Verified at the pinned commit: `filter_se_missing` is defined in `R/Step1_Filter_Imputation.R` (core computation L113-L144, as cited) and exported in `NAMESPACE` L4; `run_proteomics_pipeline(percent_missing)` forwards it at `R/Step6_Wrapper_Workflow.R` L292 and is exported in `NAMESPACE` L8. The implementation keeps proteins by the proportion of non-missing (detected) values computed within each condition — "detection count calculated within experimental groups" — with the "at least one condition" rule documented in `man/filter_se_missing.Rd` L33-L49. The label is neutral and matches the existing part-list row rather than being a new feature. Verdict confirmed.

- [Implementation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L113-L144)
- [Documentation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/filter_se_missing.Rd#L33-L49)
- [Exports](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/NAMESPACE#L4-L8)

# Not run

- Runtime behaviour, package installation, examples and test outcomes were not executed, per the skill; all evidence is source-traced at the pinned commit.
- The report's "Defects noticed" entries were not re-verified in depth, as the adversary skill checks verdicts and found features only; both cited ranges were nonetheless consistent with the report's summaries during the verdict checks.