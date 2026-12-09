---
title: "normalyzerde — IO: adversary review"
author: "unattended qpda adversary operator (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: normalyzerde
  part: io
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: IO-STD-INPUT
      outcome: "disputed"
      reason: "The criterion asks that 'feature or sample identifiers are checked for uniqueness'; sample identifiers are checked (verifyDesignMatrix L429-L437), so the report's requirement of feature-identifier uniqueness over-reads the criterion's 'or'. See 1."
    - criterion: IO-STD-OUTPUT
      outcome: "confirmed"
      reason: "Only the returned SummarizedExperiment is tested; writeNormalizedDatasets(), generateAnnotatedMatrix() and the normalyzerDE *_stats.tsv output have no tests and test_preparsers.R is empty, so the 'tested' clause (EA6.0) is not met. See 2."
    - criterion: IO-PRV-SOURCE
      outcome: "confirmed"
      reason: "Neither the NormalyzerDataset class nor the written outputs record the source software, its version or the input files; a full-text search finds no provenance recording. See 3."
  feature_checks:
    - label: reads MaxQuant output
      outcome: "confirmed"
      reason: "normalyzer(inputFormat='maxquantpep'/'maxquantprot') dispatches to maxQuantToNormalyzer(); documented in man/loadData.Rd and README.md. See 4."
    - label: reads a generic long or wide table
      outcome: "confirmed"
      reason: "inputFormat='default' reads a generic wide tab-separated matrix via loadRawDataFromFile(); the label's 'or wide' is satisfied and the report correctly notes no long-format reader exists. See 5."
    - label: reads Proteios output
      outcome: "confirmed"
      reason: "normalyzer(inputFormat='proteios') dispatches to proteiosToNormalyzer(); documented in man/loadData.Rd and README.md; no existing row covers Proteios. See 6."
    - label: reads a SummarizedExperiment object as input
      outcome: "confirmed"
      reason: "normalyzer(experimentObj=...) and normalyzerDE(experimentObj=...) accept a SummarizedExperiment; documented in the vignette; no existing row covers it. See 7."
  not_run:
    - "The tool and its tests were not executed (per the ground rules); all checks are source-traced at the pinned commit."
    - "The companion web server (quantitativeproteomics.org/normalyzerde) referenced by the README was not provided as a component; its input-format support could not be checked."
    - "The report's 'not found' features (reads DIA-NN, FragPipe, Spectronaut, AlphaDIA output; writes an analysis-ready container) were not checked, as the skill only checks 'found' and new features."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: normalyzerde
> Part: io
> Components, each to be cloned at the given version:
> - NormalyzerDE: https://github.com/ComputationalProteomics/NormalyzerDE at 172959e0bd190b656dd78f94e7cf3799df61f06d
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: NormalyzerDE at 172959e0bd190b656dd78f94e7cf3799df61f06d (HEAD verified to `172959e0bd190b656dd78f94e7cf3799df61f06d`).
- Session read: the reviewer cloned the repo, read `R/NormalyzerDE.R`, `R/preparsers.R`, `R/inputVerification.R`, `R/outputUtils.R`, `R/NormalyzerDataset.R`, `R/calculateStatistics.R`, `vignettes/vignette.Rmd`, `man/loadData.Rd`, `man/writeNormalizedDatasets.Rd`, `man/generateAnnotatedMatrix.Rd`, `README.md`, `tests/testthat/test_inputVerification.R`, `tests/testthat/test_preparsers.R`, and ran `git rev-parse`, `ls`, `wc`, `rg`/`grep` over `R/`, `man/`, `vignettes/`, `tests/`, `NEWS`, `DESCRIPTION` and the standards references. It installed only `pyyaml` (in a venv) to parse its own report YAML; it did not install or run NormalyzerDE.
- Prompt check: "passed: the session's first user message equals the rendered prompt" (quoted from `input/prompt_check.txt`).
- The session shows every evidence link cited in the report was opened by the reviewer; no cited link was never opened.

# Headline

Two of the three verdicts are confirmed; one (IO-STD-INPUT) is disputed. All four found/new features are confirmed; no false feature claims. The dispute turns on the report reading the criterion's "feature or sample identifiers" as requiring both when the tool already checks sample identifiers for uniqueness, so its ✗ is not supported by the criterion text.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| IO-STD-INPUT | ✗ | disputed | Sample identifiers are checked for uniqueness, satisfying the criterion's "feature or sample"; the report over-reads it. See 1. |
| IO-STD-OUTPUT | ✗ | confirmed | Returned SE is tested, but written outputs and generateAnnotatedMatrix are not. See 2. |
| IO-PRV-SOURCE | ✗ | confirmed | No source software, version or input files are recorded with the data. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| reads MaxQuant output | confirmed | Dispatch and documentation confirmed. See 4. |
| reads a generic long or wide table | confirmed | Reads a generic wide table; label satisfied via "or wide". See 5. |
| reads Proteios output | confirmed | Dispatch and documentation confirmed; new row. See 6. |
| reads a SummarizedExperiment object as input | confirmed | Both entry points accept it; new row. See 7. |

# Details

## 1. IO-STD-INPUT: the report over-reads the criterion's "or"

The criterion states: "Inputs are checked for length and type, with diagnostic messages, and **feature or sample identifiers** are checked for uniqueness." The report acknowledges that type/length checks with diagnostics are met and that sample-ID uniqueness is met, but concludes ✗ because "feature identifiers are never checked for uniqueness." This requires the criterion to demand *both* feature and sample identifier uniqueness, which the "or" does not say.

At the pinned commit the tool does check sample identifiers for uniqueness. `verifyDesignMatrix()` computes `if (length(unique(designColnames)) != length(designColnames))` and stops with a message ("Sample labels must be unique...") at `inputVerification.R` L429–L437. That is a uniqueness check on the identifiers the tool has. The criterion's uniqueness clause is therefore satisfied, and the report's own reasoning concedes it ("sample-ID uniqueness is met"). The report's ✗ rests entirely on the non-requirement that feature identifiers also be unique, and in the default format the rows are anonymous (no feature-ID column), so there is no separate feature identifier to check. This is a case of the report reading "or" as "and" to reach a ✗.

- [verifyDesignMatrix sample-uniqueness check](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L393-L438)

## 2. IO-STD-OUTPUT: the untested written results confirm the ✗

The criterion requires "The types and structure of returned or written results are documented and tested" (EA4.0, EA6.0, G4.0). The report's evidence is accurate: `test_inputVerification.R` contains a single test that checks the returned `SummarizedExperiment` from `setupRawDataObject()` (colData, column names, column sums, rowData, and numeric class). No test anywhere in `tests/testthat/` references `writeNormalizedDatasets()`, `generateAnnotatedMatrix()`, or the `<jobName>_stats.tsv` written by `normalyzerDE()`. `tests/testthat/test_preparsers.R` is 0 lines, so the documented MaxQuant/Proteios parsers have no tests. Under EA6.0 ("Return values from all functions should be tested"), the tool does not test all of its returned and written results, so the "tested" clause is not fully met. The report's ✗ is supported by the evidence.

- [test_inputVerification.R assertions](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_inputVerification.R#L22-L41)
- [empty test_preparsers.R](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_preparsers.R#L1-L1)
- [writeNormalizedDatasets implementation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/outputUtils.R#L21-L90)

## 3. IO-PRV-SOURCE: no provenance is recorded

The criterion requires "The source software, its version and the input files are recorded with the imported data." The report's evidence is accurate. The `NormalyzerDataset` class stores `jobName`, `rawData`, `designMatrix`, `sampleNames`, `annotationValues`, `retentionTimes`, and run flags (`isTinyRun`, `singleReplicateRun`) — no slot for input file path, source software, or software version. The `SummarizedExperiment` metadata written by `setupRawDataObject()` is `list(sample=..., group=...)`, which records column names, not provenance. `writeNormalizedDatasets()` writes `cbind(annotationColumns, methodlist)` and the raw-data table, and `normalyzerDE()` writes `annotDf` to `<jobName>_stats.tsv`; neither includes the input file names or the quantification software/version. A full-text search for provenance-like recording in `R/`, `man/`, `vignettes/`, `NEWS`, and `inst/` found none. The ✗ is supported.

- [NormalyzerDataset class definition](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDataset.R#L20-L41)
- [writeNormalizedDatasets output columns](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/outputUtils.R#L36-L90)

## 4. reads MaxQuant output: confirmed

`loadData()` dispatches `inputFormat=="maxquantpep"` and `"maxquantprot"` to `maxQuantToNormalyzer(dataPath, protLevel=FALSE/TRUE)` (`inputVerification.R` L20–L23), and `maxQuantToNormalyzer()` reads MaxQuant `peptides.txt`/`proteinGroups.txt` and validates the expected annotation columns (`preparsers.R` L14–L49). This is reachable through `normalyzer(..., inputFormat="maxquantpep"/"maxquantprot")` via `setupRawDataObject()`. The documentation links hold: `man/loadData.Rd` L12–L22 describes the inputFormat and `README.md` L103 states that Proteios or MaxQuant input is preprocessed via `preparsers.R`. The feature does what the label says.

- [maxQuantToNormalyzer](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/preparsers.R#L14-L49)
- [loadData format dispatch](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L14-L34)

## 5. reads a generic long or wide table: confirmed

`inputFormat=="default"` dispatches to `loadRawDataFromFile()` (`inputVerification.R` L16–L17, L274–L298), which reads a generic tab-separated matrix via `read.table` inside `tryCatch`. `setupRawContrastObject()` equivalently reads a wide table for the DE path. The label "reads a generic long or wide table" is satisfied by the "or wide" branch; the report correctly notes in its implementation text that only a wide tab-separated matrix is read and "no long-format reader exists" (confirmed by a search for melt/reshape/pivot/gather/stack, which found none). The vignette L41–L66 documents the wide table layout. This is a confirmed feature with a documented scope limitation, not a false claim.

- [loadRawDataFromFile](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L274-L298)
- [vignette input format](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L41-L66)

## 6. reads Proteios output: confirmed

`loadData()` dispatches `inputFormat=="proteios"` to `proteiosToNormalyzer()` (`inputVerification.R` L18–L19), which reads the Proteios export (`preparsers.R` L2–L12). This is reachable through `normalyzer(..., inputFormat="proteios")`. The documentation links hold (`man/loadData.Rd` L12–L22; `README.md` L103). No existing IO feature row covers Proteios, so it is a genuine new row; the label is neutral.

- [proteiosToNormalyzer](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/preparsers.R#L2-L12)

## 7. reads a SummarizedExperiment object as input: confirmed

`normalyzer()` accepts `experimentObj` and, when it is non-null, calls `verifySummarizedExperiment()` and sets colData/metadata (`NormalyzerDE.R` L125–L136, cited range L129–L136). `normalyzerDE()` likewise accepts `experimentObj` and verifies it (`NormalyzerDE.R` L268, L289–L294). The vignette documents this at L66 ("Alternatively the data can be provided as an instance of a `SummarizedExperiment` S4 class"). The feature does what the label says; no existing IO row covers it, so it is a genuine new row.

- [normalyzer experimentObj path](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L129-L136)
- [vignette SummarizedExperiment input](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L66-L66)

# Not run

- The tool and its tests were not executed, per the ground rules; every verdict and feature was verified by source inspection at the pinned commit.
- The companion web server (https://quantitativeproteomics.org/normalyzerde) referenced by the README was not provided as a component, so its input-format support could not be checked.
- The report's "not found" features (reads DIA-NN, FragPipe, Spectronaut, AlphaDIA output; writes an analysis-ready container) were not checked, because the skill checks only "found" features and `qpda.new_features`.
