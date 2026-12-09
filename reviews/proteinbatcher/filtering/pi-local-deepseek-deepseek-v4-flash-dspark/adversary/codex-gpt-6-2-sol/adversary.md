---
title: "ProteinBatcher — Filtering: adversary review"
author: "wolski (AI-assisted, Codex / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteinbatcher
  part: filtering
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: Codex
  model: GPT-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: FLT-STD-DOC
      outcome: "disputed"
      reason: "The cited documentation gives conflicting rules at a zero threshold. See 1."
    - criterion: FLT-UNB-LABELS
      outcome: "disputed"
      reason: "The cited wrapper range ends at imputation and does not show the testing path asserted by the report. See 2."
    - criterion: FLT-PRV-RECORD
      outcome: "disputed"
      reason: "The documented removal table has no stable source-row key when optional annotations are absent. See 3."
    - criterion: FLT-STD-TEST
      outcome: "disputed"
      reason: "The cited validation test constructs a character assay but never passes it to the filter. See 4."
  feature_checks:
    - label: filter by detection count per group
      outcome: "confirmed"
      reason: "The filter compares each group’s observed fraction with the threshold and retains a row when any group meets it. See 5."
  not_run:
    - "Package installation, builds, tests, examples, and runtime behavior, including the literal removal reason as emitted by R, were not checked under the source-only review rule."
    - "The running Codex build version and exact model variant were not available in the session metadata."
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

- Components cloned: ProteinBatcher at `ffbf19397bf870f036fd6920889c236a320c6e35`. The detached checkout resolved to the requested commit.
- Session read: The reviewer used `git init`, `fetch`, `checkout`, `rev-parse`, and `status`; directory listings and searches used `ls`, `find`, `grep`, and `head`. File reads and numbered extracts covered the review skill, template, part list, general standards, `README.md`, `DESCRIPTION`, `NEWS.md`, `R/Step1_Filter_Imputation.R`, `R/MzTab_reader.R`, `R/Step6_Wrapper_Workflow.R`, `R/Wrapper_Imputation_helpers.R`, `man/filter_se_missing.Rd`, `man/run_proteomics_pipeline.Rd`, `vignettes/Vignette.Rmd`, `tests/testthat/test-filter_se_missing.R`, and `tests/testthat/test-run_proteomics_pipeline.R`. The reviewer also inspected a bundled TSV header with `head` and `tr`, queried metadata with `env`, `pi --version`, and `date`, and wrote and reread `report.md`. Every cited file was opened and every cited range was visible. The report’s “All exit 0” summary omits a failed `cat -A` inspection, which succeeded with `cat -e`. Python YAML validation failed because PyYAML was missing, and Ruby YAML validation succeeded.
- Prompt check: “passed: the session's first user message equals the rendered prompt”. The original review prompt quoted in `input/report.md` also matches the first user message in the supplied session.

# Headline

Four verdicts are disputed and zero are confirmed under the evidence rules, with zero false feature claims and one confirmed feature. The prompt check passed, and the session shows no ProteinBatcher installation or execution.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| FLT-STD-DOC | ✓ | disputed | The cited documentation gives conflicting rules at a zero threshold. See 1. |
| FLT-UNB-LABELS | ✗ | disputed | The cited wrapper range ends at imputation and does not show the testing path asserted by the report. See 2. |
| FLT-PRV-RECORD | ✓ | disputed | The documented removal table has no stable source-row key when optional annotations are absent. See 3. |
| FLT-STD-TEST | ✗ | disputed | The cited validation test constructs a character assay but never passes it to the filter. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| filter by detection count per group | confirmed | The filter compares each group’s observed fraction with the threshold and retains a row when any group meets it. See 5. |

# Details

## 1. FLT-STD-DOC: Conflicting zero-threshold rules

The positive-threshold rule and its terms are defined, and I found no published filtering method that triggers this criterion’s primary-reference clause. The cited documentation includes zero in the accepted range and specifies a non-missing proportion of at least `percentage / 100`. For an all-missing row in a valid group, zero meets that formula. The note at the end of the same cited range describes zero in terms of having at least one observed value. The cited text therefore does not give an unambiguous rule at zero.

- [Filter source documentation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L1-L43)
- [Filter help, including the formula and zero-threshold note](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/filter_se_missing.Rd#L7-L57)

## 2. FLT-UNB-LABELS: Testing path outside the cited range

The group loop and help confirm selection by `condition`. The wrapper range cited as evidence for filtering, imputation, and testing stops at the imputation call. The testing call is at lines 305–311. The downstream contrast helper also recomputes BH adjustment after excluding proteins imputed with LDV in both contrasted conditions. That adjustment is tied to imputation status and does not account for the upstream group-dependent detection rule. I found no documentation of that rule’s consequence for inference. The underlying negative conclusion is consistent with the broader source, but the report’s cited range does not show the claimed testing path.

- [Group selection](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L119-L142)
- [Documented rule](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/filter_se_missing.Rd#L34-L57)
- [Report’s wrapper citation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L291-L299)
- [Actual testing call](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L302-L311)
- [Contrast-specific adjustment](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L97-L124)

## 3. FLT-PRV-RECORD: Removal records lack a stable row key

The cited code forms the removal table from dropped rows and adds the threshold reason. The wrapper writes it to CSV and returns both the raw and filtered objects. The standalone help explicitly permits missing `Protein.Names` and `Genes`, and the implementation fills those fields with `NA` without recording a row index or row name. Keeping the original object preserves the values but does not establish an unambiguous match from each removal record to its source row for all documented inputs. The multiline reason text does not affect this provenance judgment.

- [Removal records and identifier fallback](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L143-L160)
- [Optional annotations and return fields](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/filter_se_missing.Rd#L10-L32)
- [CSV writer](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L244-L248)
- [Wrapper write](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L291-L293)
- [Wrapper return](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L364-L370)

## 4. FLT-STD-TEST: Character-assay fixture has no assertion

The cited correctness block checks retained row counts and membership of the expected removed IDs at 50% and 60%, including an all-missing row. The removed-annotation test checks column types. The cited validation block constructs `se_chr` but ends without invoking the filter on that object or asserting an error. I found no empty-assay filter test. The suite’s zero-by-zero fixture goes to the volcano export helper, and the `list()` input in the filter test exercises the input-class guard. The missing empty-input coverage supports the negative conclusion on its own, but the cited range does not support the report’s stated character-assay coverage.

- [Claimed input validation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-filter_se_missing.R#L1-L33)
- [Fixed-data and annotation tests](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-filter_se_missing.R#L35-L87)
- [Pipeline sanity assertions](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-run_proteomics_pipeline.R#L67-L69)
- [Zero-dimensional export fixture](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-.pp_export_volcano_tables.R#L79-L106)

## 5. filter by detection count per group: Within-group detection threshold

The implementation calculates `rowMeans(!is.na(sub))` on each condition’s sample columns and combines the threshold comparisons with OR. This is a within-group detection-count rule expressed as a fraction of the group size. The cited help describes the same rule, and the wrapper forwards `percent_missing` as the filter’s `percentage` argument.

- [Per-condition implementation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L135-L142)
- [Per-condition documentation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/filter_se_missing.Rd#L34-L57)
- [Pipeline argument forwarding](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L291-L299)

# Not run

- Package installation, builds, tests, examples, and runtime behavior, including the literal removal reason as emitted by R, were not checked under the source-only review rule.
- The running Codex build version and exact model variant were not available in the session metadata.
