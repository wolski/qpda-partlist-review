---
title: "normalyzerde — IO: AI-assisted part review"
author: "unattended qpda review operator (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: normalyzerde
  part: io
  components:
    - name: NormalyzerDE
      repository: https://github.com/ComputationalProteomics/NormalyzerDE
      version: 172959e0bd190b656dd78f94e7cf3799df61f06d
      commit: 172959e0bd190b656dd78f94e7cf3799df61f06d
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: IO-STD-INPUT
      verdict: "✗"
      reason: "Type, length and sample-ID-uniqueness checks with diagnostic messages exist, but feature identifiers are never checked for uniqueness. See 1."
    - criterion: IO-STD-OUTPUT
      verdict: "✗"
      reason: "Returned and written result structures are documented, but only the returned SummarizedExperiment is tested; the written TSV outputs and the format parsers have no tests. See 2."
    - criterion: IO-PRV-SOURCE
      verdict: "✗"
      reason: "Software-specific formats (MaxQuant, Proteios) are parsed, but neither the objects nor the written files record the source software, its version, or the input files. See 3."
  features:
    - label: reads DIA-NN output
      status: "not found"
    - label: reads MaxQuant output
      status: "found"
      implementation: "normalyzer(..., inputFormat=\"maxquantpep\"|\"maxquantprot\") dispatching to maxQuantToNormalyzer()"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/preparsers.R#L14-L49 ; https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L14-L34"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/loadData.Rd#L12-L22 ; https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L103"
    - label: reads FragPipe output
      status: "not found"
    - label: reads Spectronaut output
      status: "not found"
    - label: reads AlphaDIA output
      status: "not found"
    - label: reads a generic long or wide table
      status: "found"
      implementation: "normalyzer(..., inputFormat=\"default\") dispatching to loadData() -> loadRawDataFromFile(); equivalently setupRawDataObject() / setupRawContrastObject()"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L14-L34 ; https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L274-L298"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L41-L66"
    - label: writes an analysis-ready container (e.g. SummarizedExperiment, AnnData)
      status: "not found"
  new_features:
    - label: "reads Proteios output"
      implementation: "normalyzer(..., inputFormat=\"proteios\") dispatching to proteiosToNormalyzer()"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/preparsers.R#L2-L12"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/loadData.Rd#L12-L22 ; https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L103"
    - label: "reads a SummarizedExperiment object as input"
      implementation: "normalyzer(..., experimentObj=<SummarizedExperiment>), normalyzerDE(..., experimentObj=...)"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L129-L136"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L66-L66"
  defects:
    - summary: "The roxygen docs for normalyzer() describe dataPath as 'Specify an output directory for generated files', but dataPath is the path to the input data file."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L24-L25"
    - summary: "The documented zeroToNA option ('If TRUE zeroes in the data is automatically converted to NA values') is accepted by setupRawDataObject() but never used in its body; zeros are in fact always converted to NA by preprocessData() regardless of the flag."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L76-L77 ; https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L86-L108 ; https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L190-L190"
    - summary: "loadData()'s documentation calls dataPath 'Path to design matrix', though it is the path to the data matrix."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/loadData.Rd#L10-L10"
  not_run:
    - "The companion web server (quantitativeproteomics.org/normalyzerde) mentioned in the README was not provided as a component and could not be checked; its format support is unknown."
    - "No runtime behaviour was observed: the tool and its tests were read, never executed, so error messages were not seen in action."
    - "Whether the inputFormat values cover additional quantification software beyond those documented could not be checked beyond a full-text search of R/, man/, vignettes/ and NEWS."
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

# Skill

qpda-review, from local plugin (skills directory of <repository>).

# Method

- Components cloned: NormalyzerDE at 172959e0bd190b656dd78f94e7cf3799df61f06d
- Commands run, verbatim, with their exit status:
  - `git init -q src/NormalyzerDE && git -C src/NormalyzerDE fetch -q --depth 1 https://github.com/ComputationalProteomics/NormalyzerDE 172959e0bd190b656dd78f94e7cf3799df61f06d && git -C src/NormalyzerDE checkout -q --detach FETCH_HEAD` (0)
  - `git -C src/NormalyzerDE rev-parse HEAD` (0)
  - `ls`, `rg -i -n "dia-nn|dian|dia_nn|fragpipe|spectronaut|alpha.?dia|..."`, `rg -n "writeNormalizedDatasets|generateAnnotatedMatrix|loadData|setupRawDataObject|setupRawContrastObject" src/NormalyzerDE/tests/testthat/`, `grep -n ...` over R/, man/, vignettes/, NEWS, README, tests (all 0)
  - `nl -ba` / `sed -n` line-numbered reads of R/inputVerification.R, R/preparsers.R, R/outputUtils.R, R/calculateStatistics.R, R/NormalyzerDE.R, R/NormalyzerDataset.R, vignettes/vignette.Rmd, man/loadData.Rd, man/setupRawDataObject.Rd, man/writeNormalizedDatasets.Rd, man/generateAnnotatedMatrix.Rd, tests/testthat/test_inputVerification.R, tests/testthat/test_preparsers.R (all 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

NormalyzerDE's IO consists of one wide-table reader (its own "default"/Proteios/MaxQuant formats plus a `SummarizedExperiment` input path) that feeds the normalization and differential-expression pipelines, and plain TSV outputs for normalized matrices and statistics. The input validation is unusually thorough for a proteomics tool — type, length and sample-uniqueness checks all carry detailed diagnostic messages — but feature identifiers are never checked for uniqueness, the written output structures are largely untested, and nothing records the quantification software or input files with the imported data. All three criteria come out ✗.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| IO-STD-INPUT | ✗ | Type/length checks with diagnostics and sample-ID uniqueness are met; feature-identifier uniqueness is not checked at all. See 1. |
| IO-STD-OUTPUT | ✗ | Result types and structures are documented thoroughly, but only the returned SummarizedExperiment is tested; written TSV outputs and the format parsers have no tests. See 2. |
| IO-PRV-SOURCE | ✗ | MaxQuant/Proteios files are parsed, but source software, its version and the input files are not recorded with the imported data anywhere. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| reads DIA-NN output | not found | |
| reads MaxQuant output | found | [normalyzer(inputFormat="maxquantpep"/"maxquantprot")](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/preparsers.R#L14-L49), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/loadData.Rd#L12-L22) |
| reads FragPipe output | not found | |
| reads Spectronaut output | not found | |
| reads AlphaDIA output | not found | |
| reads a generic long or wide table | found | [loadData(inputFormat="default") / loadRawDataFromFile()](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L14-L34), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L41-L66) — wide tab-separated matrix only; no long-format reader exists |
| writes an analysis-ready container (e.g. SummarizedExperiment, AnnData) | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| reads Proteios output | [normalyzer(inputFormat="proteios") / proteiosToNormalyzer()](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/preparsers.R#L2-L12) |
| reads a SummarizedExperiment object as input | [normalyzer(experimentObj=...)](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L129-L136) |

# Details

## 1. IO-STD-INPUT: input checks are strong on values and samples, absent on feature identifiers

The IO entry points are `normalyzer()` and `normalyzerDE()`, which load input through `setupRawDataObject()` / `setupRawContrastObject()` and then run the checks in `inputVerification.R`. On the type side, `verifyValidNumbers()` (cited standards G2.0, G2.1) checks every data field against a regex for numeric-or-NA-or-null values and stops with a detailed message naming the invalid fields and the first offending rows; it also flags sub-1 values that would go negative under the tool's log transform. On the length/structure side, `verifyDesignMatrix()` checks that the sample column exists in the design, that every design sample is present in the data matrix, that the selected column count matches, and that sample labels are unique; `loadDesign()` checks that the sample and group columns exist in the design header; `loadRawDataFromFile()` wraps `read.table` in `tryCatch` that converts read errors and warnings into diagnostic messages. `getVerifiedNormalyzerObject()` additionally checks per-sample non-NA counts against a threshold and replicate requirements. All of these carry informative `stop()` messages, satisfying the "diagnostic messages" clause (G2.9 is about type-conversion diagnostics; the tool's format conversions emit messages for zero/empty/null replacement, but the design's main conversions are silent — this is subsumed by the missing feature-ID check below).

What is missing is the second half of the criterion: feature identifiers are never checked for uniqueness (EA2.1). Input data is read into an anonymous matrix (`loadRawDataFromFile` uses `read.table(header=FALSE)` then coerces to matrix; `maxQuantToNormalyzer` likewise returns a character matrix), so there is no index/feature column at all; annotation columns such as MaxQuant `Protein.IDs` or `Leading.razor.protein` are kept as plain annotation and duplicate feature IDs pass through without any check (`grep` for uniqueness checks found only the sample-label check at inputVerification.R L429–L437). Per the no-partial rule, the verdict is ✗: sample-identifier uniqueness is checked, feature-identifier uniqueness is not.

- [loadData format dispatch](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L14-L34)
- [loadRawDataFromFile](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L274-L298)
- [verifyValidNumbers](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L307-L358)
- [verifyDesignMatrix incl. sample-uniqueness check](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L393-L438)
- [getVerifiedNormalyzerObject check sequence](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L190-L253)

## 2. IO-STD-OUTPUT: results are documented, but mostly untested

Documentation is present for both returned and written results (EA4.0, G4.0): `setupRawDataObject()` and `setupRawContrastObject()` document that they return a `SummarizedExperiment` with assay/colData/rowData; `writeNormalizedDatasets()` documents its TSV output files including suffix parameters; `generateAnnotatedMatrix()` documents the returned annotated data frame; the vignette describes the expected input table layout, the SummarizedExperiment structure ("the raw data as the default assay, the design matrix as colData and annotation rows as rowData") and the written outputs step by step.

Testing (EA6.0) is thin. The only IO test, `test_inputVerification.R`, checks that `setupRawDataObject()` reproduces the input in the returned SummarizedExperiment (colData identical, column names identical, data sums equal, rowData equal) — good coverage of one returned object, including type via `class(se_data) <- "numeric"`. However, `grep` over `tests/testthat/` shows no test touches `writeNormalizedDatasets()`, `generateAnnotatedMatrix()` or the `*_stats.tsv` written by `normalyzerDE()`, so the structure of the written results is untested. Moreover `tests/testthat/test_preparsers.R` is an empty file (0 lines), so the documented MaxQuant and Proteios parsers (`preparsers.R`) have no tests at all — the format-parsing code paths that the README describes are entirely unverified. Half of the criterion ("documented") is met; the "tested" half is only partly met and the main written artefacts are not tested, so the verdict is ✗.

- [test_inputVerification.R assertions on the returned SummarizedExperiment](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_inputVerification.R#L22-L41)
- [writeNormalizedDatasets implementation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/outputUtils.R#L21-L90)
- [writeNormalizedDatasets man page](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/writeNormalizedDatasets.Rd#L17-L37)
- [vignette: written normalization matrices](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L261-L268)
- [vignette: written annotated statistics table](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L307-L317)
- [empty test file for the format parsers](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_preparsers.R#L1-L1)

## 3. IO-PRV-SOURCE: no provenance recorded with imported data

The tool parses software-specific output — MaxQuant `peptides.txt` and `proteinGroups.txt` (`maxQuantToNormalyzer`, which even validates the expected MaxQuant annotation columns) and Proteios exports (`proteiosToNormalyzer`) — so it knows, from the `inputFormat` argument, which source software produced the data. But nothing downstream records that. The `NormalyzerDataset` class stores `jobName`, `rawData`, `designMatrix`, `sampleNames`, `annotationValues`, `retentionTimes` and run flags — no slot for input file path, source software or software version. The written outputs (`writeNormalizedDatasets` → `<method>-normalized.txt` and `submitted_rawdata.txt`; `normalyzerDE` → `<jobName>_stats.tsv`) contain only annotation columns plus values and statistics columns; neither the input file names nor the quantification software or its version appear. A full-text search of the repository for provenance-like recording (input paths stored in objects, session metadata, source-software fields) found none. The criterion is therefore not met: the tool imports software-specific formats but discards their provenance.

- [NormalyzerDataset class definition (slots, no provenance fields)](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDataset.R#L19-L40)
- [maxQuantToNormalyzer discards source after parsing](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/preparsers.R#L14-L49)
- [writeNormalizedDatasets output columns](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/outputUtils.R#L36-L90)

# Defects noticed

- `normalyzer()`'s roxygen docs describe `dataPath` as "Specify an output directory for generated files. Defaults to current working directory", but `dataPath` is the path to the input data file (it is passed to `setupRawDataObject` as the data path); the `outputDir` parameter is the output directory. [NormalyzerDE.R L24-L25](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L24-L25)
- The documented `zeroToNA` option ("If TRUE zeroes in the data is automatically converted to NA values") is accepted by `setupRawDataObject()` and passed through `normalyzer()`, but the parameter is never referenced in the function body; instead `getVerifiedNormalyzerObject()` calls `preprocessData()` unconditionally, which always replaces 0 with NA. The documented opt-in behaviour does not match the code. [inputVerification.R L76-L77](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L76-L77), [L86-L108](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L86-L108), [L190](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L190-L190), [L449-L477](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L449-L477)
- `loadData()`'s man page describes `dataPath` as "File path to design matrix", though it is the path to the data matrix. [loadData.Rd L10](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/loadData.Rd#L10-L10)
- `tests/testthat/test_preparsers.R` exists but is empty, leaving the documented MaxQuant/Proteios preprocessing without tests. [test_preparsers.R](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_preparsers.R#L1-L1)

No instructions addressed to reviewers or AI agents were found in the repository.

# Not run

- The companion web server (https://quantitativeproteomics.org/normalyzerde) referenced by the README was not provided as a component; its input-format support could not be checked.
- The tool and its tests were read, never executed; runtime behaviour of the parsers and validators (e.g. actual error-message output) was not observed.
- Coverage of quantification-software formats was assessed by reading `R/`, `man/`, `vignettes/` and `NEWS` plus full-text searches; other components or plugins that might add format readers were out of scope.