---
title: "proteinbatcher — Filtering: adversary review"
author: "unattended qpda adversary review run (AI-assisted, Codex version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteinbatcher
  part: filtering
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: Codex version unavailable
  model: GPT-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: FLT-STD-DOC
      outcome: "disputed"
      reason: "The filter rule is documented and the report identifies no published method that would require a citation. See 1."
    - criterion: FLT-UNB-LABELS
      outcome: "confirmed"
      reason: "The filter uses condition labels and the documented testing workflow does not address that selection. See 2."
    - criterion: FLT-PRV-RECORD
      outcome: "disputed"
      reason: "The design has a traceability gap, but the cited test checks column types and the cited wrapper range omits the raw return. See 3."
    - criterion: FLT-STD-TEST
      outcome: "confirmed"
      reason: "Known results and an all-missing row are tested, with no empty-input filter test found. See 4."
  feature_checks:
    - label: "filter by detection count per group"
      outcome: "confirmed"
      reason: "The documented filter applies a within-group threshold to observed counts divided by group size. See 5."
  not_run:
    - "Package code, tests, examples and builds were not run under the static-only review rules."
    - "The exact Codex harness version and deployed model identifier were unavailable."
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

- Components cloned: ProteinBatcher at `ffbf19397bf870f036fd6920889c236a320c6e35`.
- Session read:
  - The reviewer listed the skill references, searched the part list, and opened the skill, part list, report template and general standards.
  - The reviewer initialized the Git repository, fetched and checked out the requested commit, verified HEAD, and listed the repository and package directories.
  - Direct reads and numbered excerpts covered `README.md`, `R/Step1_Filter_Imputation.R`, `R/Step6_Wrapper_Workflow.R`, `R/Wrapper_Imputation_helpers.R`, `R/test_limma_helpers.R`, `man/filter_se_missing.Rd`, `vignettes/Vignette.Rmd`, and the filter and pipeline test files.
  - The reviewer used grep to look for filtering, peptide and score handling, reader functions, references, bias and censoring, test callers, and source headers. The matches included excerpts from `DESCRIPTION` and `R/MzTab_reader.R`. The NEWS search in the combined wrapper command returned exit 1 after the wrapper excerpt printed.
  - The reviewer checked pi environment metadata and the harness package version, wrote `report.md`, attempted to parse its YAML with Python, and checked criterion and feature counts, verdict lines and pinned links with grep.
  - The report's command list is abbreviated and several entries described as verbatim omit output limits or companion commands. The citation search ending in `head` does not establish the reported grep exit 1. The score/PEP/q-value query shown in the session targeted `R/`, so the reported search of documentation for those terms is unsupported. The session shows no package installation or execution.
- Prompt check: “passed: the session's first user message equals the rendered prompt”

# Headline

Two of the four verdicts are confirmed and two are disputed. The reported per-group filter is confirmed, with zero false feature claims.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| FLT-STD-DOC | ✗ | disputed | The filter rule is documented and the report identifies no published method that would require a citation. See 1. |
| FLT-UNB-LABELS | ✗ | confirmed | The filter uses condition labels and the documented testing workflow does not address that selection. See 2. |
| FLT-PRV-RECORD | ✗ | disputed | The design has a traceability gap, but the cited test checks column types and the cited wrapper range omits the raw return. See 3. |
| FLT-STD-TEST | ✗ | confirmed | Known results and an all-missing row are tested, with no empty-input filter test found. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| filter by detection count per group | confirmed | The documented filter applies a within-group threshold to observed counts divided by group size. See 5. |

# Details

## 1. FLT-STD-DOC: conditional reference requirement

The roxygen and help text specify how the filter computes the proportion of observed values and which rows it retains. The vignette identifies the pipeline parameter. The two cited DESCRIPTION lines are the URL and bug-report fields, which the session surfaced through grep. G1.3 supports the requirement for clear terminology. G1.0 is written for statistical software generally, while FLT-STD-DOC requires a primary reference for a filter where it implements a published method. The report describes the rule as a heuristic and identifies no published method that it implements. Its package-wide citation argument therefore does not justify a failing verdict for this criterion.

- [Filter rule in the roxygen documentation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L1-L17)
- [Filter help and threshold notes](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/filter_se_missing.Rd#L33-L59)
- [Workflow parameters in the vignette](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L171-L188)
- [Package and issue tracker URLs](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/DESCRIPTION#L19-L20)

## 2. FLT-UNB-LABELS: condition labels affect retention

The implementation reads `condition` and retains a protein if any condition passes. The pipeline filters before imputation and limma. The filter help and pipeline documentation describe preprocessing without explaining the consequence of group-based selection for inference. The cited limma code recalculates BH adjustments using contrast-specific imputation status. Its adjustment criterion is whether both groups received LDV imputation, which does not account for the earlier decision to retain a protein based on condition labels. The session opened both cited code ranges.

- [Condition-based filtering](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L110-L142)
- [Pipeline filtering and testing order](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L291-L315)
- [Imputation-aware BH adjustment](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L97-L124)

## 3. FLT-PRV-RECORD: removal records and recovery

The standalone filter permits unannotated input and returns a reason and optional annotations for removals, without row positions or the removed assay values. That leaves a genuine traceability gap for the standalone output. The wrapper writes the removal table to CSV and preserves the raw and filtered objects, so the criterion's recoverability clause does not itself require the standalone function to return a second assay. The cited test only checks that both annotation columns have character type. It never asserts that their values are `NA`. Also, the cited wrapper lines 291–293 show the filter call and export, while the return is at lines 364–369, outside the session's numbered wrapper excerpts. The cited vignette range describes the summary CSV. The verdict is disputed on its evidence even though the documented annotation fallback is real.

- [Documented optional annotations and return fields](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/filter_se_missing.Rd#L10-L31)
- [Removal table and standalone return](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L143-L163)
- [Annotation column type checks](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-filter_se_missing.R#L74-L87)
- [CSV export implementation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L242-L249)
- [Pipeline filter and export calls](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L291-L293)
- [Pipeline return fields](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L364-L369)
- [Removal CSV described in the vignette](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L293-L301)

## 4. FLT-STD-TEST: empty-input coverage

The filter test asserts hand-computed outcomes at 50% and 60%, including removal of the all-missing P3 row. At 100% the separate annotation test checks column types, so it does not independently assert removal of the all-missing row. The pipeline test checks the retained row count against the raw count and tests the removal table's type. Searching the filtering callers in the tests found no zero-length filter input, so the gap under G5.8a independently supports the negative verdict under FLT-STD-TEST. The character-assay fixture is unused despite the implementation's numeric guard. That omission concerns unsupported-type coverage under G5.8b, which this criterion does not cite.

- [Filter fixtures and assertions](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-filter_se_missing.R#L1-L87)
- [Numeric assay guard](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L114-L118)
- [Pipeline filtering assertions](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-run_proteomics_pipeline.R#L67-L69)

## 5. filter by detection count per group: implementation and documentation agree

The filter calculates the number of observed entries divided by the number of samples within each condition. It keeps a row when that proportion meets the threshold in any condition. The help gives the same formula, and the pipeline passes `percent_missing` as the filter's `percentage` argument. The rule implements the feature row through a group-size-normalized detection count.

- [Filter implementation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L99-L164)
- [Pipeline call](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L291-L293)
- [Filter help](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/filter_se_missing.Rd#L33-L59)

# Not run

- Package code, tests, examples and builds were not run under the static-only review rules.
- The exact Codex harness version and deployed model identifier were unavailable.
