---
title: "normalyzerde — IO: adversary review"
author: "qpda adversary review (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: normalyzerde
  part: io
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: IO-STD-INPUT
      outcome: "confirmed"
      reason: "The cited loaders and verifiers exist on the documented entry-point path and carry the length, type, diagnostic and uniqueness checks the criterion names. See 1."
    - criterion: IO-STD-OUTPUT
      outcome: "confirmed"
      reason: "No test in tests/ touches writeNormalizedDatasets, the _stats.tsv table or setupRawContrastObject, so the written structure is untested as claimed. See 2."
    - criterion: IO-PRV-SOURCE
      outcome: "confirmed"
      reason: "The object metadata holds only column names and only the package version reaches the report; nothing records the source software or input paths. See 3."
  feature_checks:
    - label: reads MaxQuant output
      outcome: "confirmed"
      reason: "maxQuantToNormalyzer exists, is reachable through loadData's inputFormat, and the man page names both MaxQuant formats. See 4."
    - label: reads a generic long or wide table
      outcome: "confirmed"
      reason: "The 'default' branch reads any tab-separated wide table, but only the wide variant; the row label is disjunctive, so it stands. See 5."
    - label: reads Proteios output
      outcome: "confirmed"
      reason: "proteiosToNormalyzer exists and is documented, and no existing IO row covers a Proteios reader. See 6."
    - label: accepts a SummarizedExperiment container as input
      outcome: "confirmed"
      reason: "Both entry points take experimentObj and verify it, and the vignette documents it; the existing container row is about writing, not reading. See 7."
  not_run:
    - "No R code, tests or examples were executed; all checks are static reads of the pinned tree, as required by the skill."
    - "External resources (Bioconductor build-status badges, quantitativeproteomics.org links in the README) were not fetched, so any documentation that exists only online could not be checked."
    - "Whether the PrePAIReD comparison table would class a thin read.table wrapper for Proteios as a feature row of its own was not checked; the partlist rows carry no such definition."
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

- Components cloned: NormalyzerDE at `172959e0bd190b656dd78f94e7cf3799df61f06d` (`git -C src/NormalyzerDE rev-parse HEAD` returns exactly that SHA)
- Session read: the session is a pi session of 145 lines. Tool calls show the reviewer read the qpda-review skill, its `partlist.yaml`, `criteria.md`, `features.md`, `report-template.md` and `standards/general.md` / `standards/eda.md`; cloned the component with `git init`/`fetch`/`checkout` and verified the SHA with `git rev-parse HEAD`; then read `README.md`, `DESCRIPTION`, `NAMESPACE`, `R/preparsers.R`, `R/NormalyzerDE.R`, `R/inputVerification.R`, `R/outputUtils.R`, `R/generatePlots.R`, `vignettes/vignette.Rmd`, `man/loadData.Rd`, `man/setupRawDataObject.Rd`, `man/normalyzer.Rd`, `man/normalyzerDE.Rd`, `man/writeNormalizedDatasets.Rd`, `man/setupRawContrastObject.Rd`, `tests/testthat/test_inputVerification.R`, `test_analyzeResults.R`, `test_utils.R`, `test_calculateStatistics.R`, `test_normMethods.R`, listed `tests/testthat/`, `inst/extdata`, `inst/testdata` and `man/`, and ran read-only `grep -rin` sweeps for the other software names, for writers, for uniqueness checks and for provenance keywords. It then wrote `report.md` and checked its YAML. Nothing installed, loaded or executed the tool; no files in the clone were modified (`git status --short` is empty). Every file the report cites was opened by the session.
- Prompt check: "passed: the session's first user message equals the rendered prompt"

# Headline

All three verdicts are confirmed and no feature claim is false: every cited line range shows the code or documentation the report says is there, and the two negative grounds behind the ✗ verdicts (untested written outputs, unrecorded source provenance) survive an independent search of the tests and of the package's writers. Two qualifications are recorded rather than disputed: the row "reads a generic long or wide table" is satisfied only by the wide variant, and the report's G4.0 sub-claim in IO-STD-OUTPUT is arguable, but neither changes its verdict. No prompt-injection or instruction-like text was found in the repository.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| IO-STD-INPUT | ✓ | confirmed | Loaders and verifiers named in the criterion are present on the documented path with the claimed checks. See 1. |
| IO-STD-OUTPUT | ✗ | confirmed | No test exercises the written-file outputs or the stats table; documentation alone does not meet "documented and tested". See 2. |
| IO-PRV-SOURCE | ✗ | confirmed | Neither the object metadata nor any writer records the source software, its version or the input paths. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| reads MaxQuant output | confirmed | `maxQuantToNormalyzer` reachable via `inputFormat`, documented in the man page. See 4. |
| reads a generic long or wide table | confirmed | The default branch reads a generic wide table; no long-format reader exists, which the disjunctive label permits. See 5. |
| reads Proteios output | confirmed | `proteiosToNormalyzer` exists and is documented; not covered by an existing IO row. See 6. |
| accepts a SummarizedExperiment container as input | confirmed | `experimentObj` is accepted and verified by both entry points and documented in the vignette. See 7. |

# Details

## 1. IO-STD-INPUT: the four named checks are on the documented path

I opened each cited range. `loadData` dispatches on `inputFormat` and stops with the list of valid formats for an unknown value (lines 14-34), and `loadDesign` stops when `sampleCol`/`groupCol` are absent from the design header before coercing the sample column to character and the group column to factor (lines 48-67). `verifyDesignMatrix` (393-438) stops on a missing sample column, on design samples absent from the data matrix, on a sample-count mismatch and on duplicate sample labels; `verifyValidNumbers` (307-358) stops with a message listing the offending fields and their rows and ends with "Input data checked. All fields are valid."

I also checked the path, which the report asserts but does not fully show: `verifyDesignMatrix` is called from `setupRawDataObject` (line 94), `setupRawContrastObject` (141) and `verifySummarizedExperiment` (377), and `verifyValidNumbers` is called from the verified-object construction at line 211, which both `normalyzer` and `normalyzerDE` reach. So the checks are not orphaned helpers. Length, type, diagnostics and identifier uniqueness are all covered, and the ✓ stands. The G2.9 nuance about the `header=FALSE` read is correctly placed by the reviewer under Defects noticed rather than folded into the verdict, which is the right scope handling.

- [loadData dispatch and unknown-format stop](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L14-L34)
- [verifyDesignMatrix checks](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L393-L438)
- [verifyValidNumbers check and diagnostic](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L307-L358)

## 2. IO-STD-OUTPUT: the written outputs are documented but genuinely untested

The cited output evidence is accurate: `writeNormalizedDatasets` builds `<method><normSuffix>` files from annotation columns plus the normalized matrix and then writes `rawdataName` (outputUtils.R 21-91), `normalyzerDE` writes `<jobName>_stats.tsv` from the annotated matrix (NormalyzerDE.R 310-314), and both man pages describe the parameters and the processing steps. `test_inputVerification.R` lines 22-41 do assert the `SummarizedExperiment` structure (colData equal to the design, column sums and column names equal to the raw data, rowData equal to the annotation block), and `test_normMethods.R` lines 13-38 assert dimensions and column sums for one normalization, so the report's "testing is partial" is a fair description of what it cites.

For a ✗ I looked for what the reviewer might have missed. `tests/` contains exactly seven test files plus `testthat.R`, and none of them mentions `writeNormalizedDatasets`, `_stats`, `setupRawContrastObject` or `normalyzerDE(`; the only hits for those names in the package are in the vignette. `tests/testthat/test_preparsers.R` exists but is a zero-byte file. So the written-file structure really is asserted nowhere, and since the IO part explicitly covers "writing results", documentation plus partial testing does not satisfy "documented and tested". The verdict is confirmed.

One qualification, which does not change the outcome: the report's second ground, that G4.0 is not implemented, is arguable. G4.0 asks software that writes to local files to "parse parameters specifying file names to ensure appropriate file suffixes are automatically generated where not provided", and `writeNormalizedDatasets` does take file-name parameters (`normSuffix="-normalized.txt"`, `rawdataName="submitted_rawdata.txt"`) whose defaults supply the suffix. The reviewer's reading — suffixes are fixed or parameterised rather than derived from a bare name — is defensible but not the only one; the verdict rests safely on the untested output alone.

- [writeNormalizedDatasets implementation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/outputUtils.R#L21-L91)
- [normalyzerDE writes the stats table](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L310-L314)
- [test_inputVerification.R: SummarizedExperiment structure](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_inputVerification.R#L22-L41)

## 3. IO-PRV-SOURCE: nothing records the source software or the input files

`plotFrontPage` (generatePlots.R 232-258) does record the package version, as the report says. On the data side, `setupRawDataObject` sets `metadata=list(sample=sampleColName, group=groupColName)` (inputVerification.R 101-107) and `setupRawContrastObject` sets `metadata=list(sample=sampleColName)` (146-151); the `normalyzer` branch that takes an `experimentObj` overwrites the metadata with the same two column names (NormalyzerDE.R 133-135).

Searching the whole `R/` directory, the only writers are the three `write.table` calls (NormalyzerDE.R 314, outputUtils.R 77 and 84); there is no `sessionInfo`, `Sys.info`, `saveRDS` or log file, and `inputFormat` appears only in the parsing dispatch. So neither the quantification software nor its version nor the input paths are carried with the imported data, and the ✗ is confirmed.

- [setupRawDataObject metadata](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L101-L107)
- [NormalyzerDE version on the report front page](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/generatePlots.R#L232-L258)

## 4. reads MaxQuant output: parser exists, is reachable and is documented

`maxQuantToNormalyzer` (preparsers.R 14-49) selects `Sequence`/`Mass`/`Proteins`/`Leading.razor.protein`/`PEP`/`Charges` for peptide level or `Protein.IDs`/`Majority.protein.IDs`/`Fasta.headers` for protein level, collects the `Intensity.` columns, and stops with a diagnostic when the annotation columns are missing. It is reachable from the documented entry point: `normalyzer` takes `inputFormat` and its example uses `"maxquantprot"` (NormalyzerDE.R 84), and `man/loadData.Rd` lines 12-21 name the `maxquantpep` and `maxquantprot` formats. The label and the evidence match.

- [maxQuantToNormalyzer](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/preparsers.R#L14-L49)
- [loadData man page on input formats](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/loadData.Rd#L12-L21)

## 5. reads a generic long or wide table: the wide half is implemented, the long half is not

The cited range is correct: the `"default"` branch of `loadData` calls `loadRawDataFromFile` (inputVerification.R 16-17), which reads a tab-separated file with `read.table(header=FALSE)` and returns it as a matrix (274-298), and `setupRawDataObject` then splits sample columns from annotation columns. `vignette.Rmd` 41-56 documents exactly this wide layout with a header row, annotation column and sample columns. I searched the package for long-format handling (a `long` grep over R, Rmd and Rd files) and found none, so a stacked long table with repeated sample identifiers is not accepted. Since the row label is "long **or** wide", reading a generic wide table satisfies it, and the confirmed outcome stands; the asymmetry is worth carrying into the row.

- [loadData default branch](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L14-L18)
- [vignette input format](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L41-L56)

## 6. reads Proteios output: a real, documented reader that no existing row covers

`proteiosToNormalyzer` (preparsers.R 2-12) reads a Proteios tab file with `header=FALSE` and returns the matrix; `loadData` dispatches to it for `inputFormat="proteios"` and lists it among the valid formats, and `man/loadData.Rd` plus `man/setupRawDataObject.Rd` name the Proteios format. The label is neutral. It is not a duplicate: the other IO rows are DIA-NN, MaxQuant, FragPipe, Spectronaut, AlphaDIA and the generic table, and the generic row describes NormalyzerDE's own default format, not a named external software output, which is how the sibling software rows are framed. One caveat for the row: the reader is a thin `read.table` wrapper that performs no Proteios-specific parsing, and `tests/testthat/test_preparsers.R` is empty, so nothing tests it.

- [proteiosToNormalyzer](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/preparsers.R#L2-L12)
- [loadData man page](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/loadData.Rd#L12-L21)

## 7. accepts a SummarizedExperiment container as input: implemented in both entry points and documented

`normalyzer` branches on `experimentObj`, calling `verifySummarizedExperiment` and coercing the sample column to character before setting the metadata (NormalyzerDE.R 125-136); `normalyzerDE` does the same verification (289-294). `vignette.Rmd` line 66 states that the data can alternatively be provided as a `SummarizedExperiment` instance, and lines 74-75 and 110-120 show the `experimentObj` argument in use. The label is neutral, and it is not a duplicate of the existing "writes an analysis-ready container" row, which concerns output rather than input.

- [experimentObj branch in normalyzer](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L125-L136)
- [vignette: SummarizedExperiment as input](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L66)

# Not run

- No R code, tests, scripts or examples were executed and nothing was installed; every check is a static read of the pinned tree, as the skill requires.
- The Bioconductor build-status badges and the `quantitativeproteomics.org` links in the README (including the input-format help page) are external and were not fetched, so formats or output layouts documented only there could not be checked.
- The PrePAIReD comparison table was not consulted; whether a thin `read.table` wrapper for Proteios would merit a row of its own is therefore judged only against the IO rows in `partlist.yaml`.