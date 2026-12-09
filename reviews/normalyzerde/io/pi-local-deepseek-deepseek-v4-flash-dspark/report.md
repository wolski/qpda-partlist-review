---
title: "normalyzerde — IO: AI-assisted part review"
author: "qpda part review (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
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
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: IO-STD-INPUT
      verdict: "✓"
      reason: "Input loading and verification assert length, type and sample-identifier uniqueness with informative diagnostic messages. See 1."
    - criterion: IO-STD-OUTPUT
      verdict: "✗"
      reason: "Output types are documented and the SummarizedExperiment return and normalization content are tested, but the written-file outputs (writeNormalizedDatasets TSV files and the normalyzerDE stats table) are not tested for structure, and G4.0 suffix handling is not implemented. See 2."
    - criterion: IO-PRV-SOURCE
      verdict: "✗"
      reason: "The tool records its own version in the report front page but does not record the source quantification software, its version, or the input file paths with the imported data. See 3."
  features:
    - label: reads DIA-NN output
      status: "not found"
    - label: reads MaxQuant output
      status: "found"
      implementation: "loadData(dataPath, inputFormat='maxquantpep'/'maxquantprot') -> maxQuantToNormalyzer"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/preparsers.R#L14-L49"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/loadData.Rd#L12-L21"
    - label: reads FragPipe output
      status: "not found"
    - label: reads Spectronaut output
      status: "not found"
    - label: reads AlphaDIA output
      status: "not found"
    - label: reads a generic long or wide table
      status: "found"
      implementation: "loadData(dataPath, inputFormat='default') -> loadRawDataFromFile, then setupRawDataObject"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L14-L18"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L41-L56"
    - label: writes an analysis-ready container (e.g. SummarizedExperiment, AnnData)
      status: "not found"
  new_features:
    - label: reads Proteios output
      implementation: "loadData(dataPath, inputFormat='proteios') -> proteiosToNormalyzer"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/preparsers.R#L2-L12"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/loadData.Rd#L12-L21"
    - label: accepts a SummarizedExperiment container as input
      implementation: "normalyzer(experimentObj=...) / normalyzerDE(experimentObj=...)"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L125-L136"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L66"
  defects:
    - summary: "The vignette documents the default input as a header row followed by data rows, but the loader reads with header=FALSE and then assigns the first row as column names (insertion of column names where none were provided) without a diagnostic message, contrary to G2.9."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L90-L92"
    - summary: "The vignette and README describe loading the input from a data file and a design file, but the SummarizedExperiment produced by setupRawDataObject keeps only the sample and group column names in its metadata, so the source file and source software are not retained on the object that carries the imported data."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L101-L107"
  not_run:
    - "None of the tool's code was installed, loaded or executed; tests were read, not run."
    - "The external Bioconductor build status and the web server links in the README were not checked; only the pinned commit's local repository content was inspected."
    - "The README's input-format help link (quantitativeproteomics.org/normalyzerde/help) is external and was not fetched."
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

qpda-review, from the local plugin (skill directory `<repository>/skills/qpda-review`).

# Method

- Components cloned: NormalyzerDE at `172959e0bd190b656dd78f94e7cf3799df61f06d` (verified by `git rev-parse HEAD`).
- Commands run, verbatim, with their exit status:
  - `git init -q src/NormalyzerDE && git -C src/NormalyzerDE fetch -q --depth 1 https://github.com/ComputationalProteomics/NormalyzerDE 172959e0bd190b656dd78f94e7cf3799df61f06d && git -C src/NormalyzerDE checkout -q --detach FETCH_HEAD` (exit 0)
  - `git -C src/NormalyzerDE rev-parse HEAD` (exit 0) → `172959e0bd190b656dd78f94e7cf3799df61f06d`
  - Read-only inspection only: `ls`, `nl -ba`, `grep -rin`, `sed -n`.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

NormalyzerDE's IO part loads a quantification table from a tab-separated file or a `SummarizedExperiment` object, preprocesses Proteios and MaxQuant peptide/protein outputs into its standard wide format, verifies the design against the data, and writes normalized matrices plus a statistics table to tab-separated files. The part is well covered on the input side (generic and MaxQuant reading, input verification) and is documented, but the written-file outputs are not tested for structure and the source software/version/input-file provenance is not recorded with the imported data.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| IO-STD-INPUT | ✓ | Input loading and verification assert length, type and sample-identifier uniqueness with informative diagnostic messages. See 1. |
| IO-STD-OUTPUT | ✗ | Output types are documented and the SummarizedExperiment return and normalization content are tested, but the written-file outputs and the stats table are not tested for structure, and G4.0 suffix handling is not implemented. See 2. |
| IO-PRV-SOURCE | ✗ | Only the tool's own version is recorded on the report front page; the source software, its version and the input files are not recorded with the imported data. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| reads DIA-NN output | not found | |
| reads MaxQuant output | found | [maxQuantToNormalyzer](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/preparsers.R#L14-L49), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/loadData.Rd#L12-L21) |
| reads FragPipe output | not found | |
| reads Spectronaut output | not found | |
| reads AlphaDIA output | not found | |
| reads a generic long or wide table | found | [loadData(inputFormat='default') / loadRawDataFromFile](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L14-L18), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L41-L56) |
| writes an analysis-ready container (e.g. SummarizedExperiment, AnnData) | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| reads Proteios output | [proteiosToNormalyzer](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/preparsers.R#L2-L12), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/loadData.Rd#L12-L21) |
| accepts a SummarizedExperiment container as input | [normalyzer(experimentObj=...)](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L125-L136), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L66) |

# Details

## 1. IO-STD-INPUT: inputs are checked for length and type, with diagnostic messages, and identifiers are checked for uniqueness

The IO entry points `normalyzer` and `normalyzerDE` funnel data loading through `setupRawDataObject` / `setupRawContrastObject`, which call `loadData` (for the data file) and `loadDesign` (for the design file). `loadData` dispatches on `inputFormat` and stops with the list of valid formats when given an unknown value; `loadDesign` checks that the configured sample and group columns are present in the design header before coercing the sample column to character and the group column to factor.

- [loadData dispatch and unknown-format stop](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L14-L34)
- [loadDesign header and type coercion](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L48-L67)

Length and type assertions are carried out by `verifyDesignMatrix` and `verifyValidNumbers`. `verifyDesignMatrix` checks that every design sample column exists in the data matrix, that the number of selected columns equals the number of design samples, and that sample labels are unique; `verifyValidNumbers` checks that all non-NA fields match a numeric/NA/null pattern and emits a detailed error listing the offending rows and their content, with a final "Input data checked. All fields are valid." message.

- [verifyDesignMatrix: length and sample-identifier uniqueness](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L393-L438)
- [verifyValidNumbers: numeric type check and diagnostic error](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L307-L358)

These cover the four parts of the criterion: length (sample-count mismatch stop), type (numeric-content check), diagnostic messages (informative `stop`/`message` strings), and identifier uniqueness (sample labels). One nuance: G2.9 asks for diagnostic messages on type conversions that add information (here the loader reads the raw file with `header=FALSE` and then assigns the first row as column names, see `setupRawDataObject` lines 90-92) and none is emitted; this is noted under Defects noticed and does not break the criterion's core assertion.

## 2. IO-STD-OUTPUT: types and structure of returned or written results are documented and tested

The output side is documented. `writeNormalizedDatasets` writes each normalized matrix (annotation columns followed by sample columns) to `<jobdir>/<method>-normalized.txt` plus a `submitted_rawdata.txt`, and its man page documents the parameters and return value; `normalyzerDE` builds an annotated matrix and writes `<jobName>_stats.tsv`, documented in the man page's step list.

- [writeNormalizedDatasets implementation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/outputUtils.R#L21-L91)
- [writeNormalizedDatasets man page](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/writeNormalizedDatasets.Rd#L1-L37)
- [normalyzerDE stats output](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L310-L314) and [its documented steps](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/normalyzerDE.Rd#L80-L100)

Testing is partial. The `SummarizedExperiment` returned by `setupRawDataObject` is tested for its colData, assay and rowData structure, and the normalization matrices (the content that is written) are tested for dimensions and column sums.

- [test_inputVerification.R: SummarizedExperiment structure](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_inputVerification.R#L22-L41)
- [test_normMethods.R: normalization dimensions and column sums](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_normMethods.R#L13-L38)

However, there is no test that exercises `writeNormalizedDatasets`, the `normalyzerDE` stats table, or `setupRawContrastObject`; the written-file output structure (annotation-column/sample-column layout, column names, the `_stats.tsv` table) is documented but not asserted by a test. G4.0 (parse file-name parameters to auto-generate suffixes) is not implemented: file names are built with a fixed/parameterised suffix (`-normalized.txt`, `submitted_rawdata.txt`, `_stats.tsv`) rather than derived from a user-supplied bare name. Because the criterion requires the output structure to be both documented and tested, and the primary written outputs are not tested, the criterion is only half met.

## 3. IO-PRV-SOURCE: source software, its version and the input files are recorded with the imported data

The tool records the NormalyzerDE package version on the front page of the evaluation report and prints it at the start of a run, but the `SummarizedExperiment` metadata created by `setupRawDataObject` / `setupRawContrastObject` stores only the sample and group column names.

- [metadata stores only sample and group column names](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L101-L107) and [setupRawContrastObject metadata](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L146-L151)
- [NormalyzerDE version recorded on the report front page](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/generatePlots.R#L232-L258)

Nothing records the quantification software that produced the input (for example the MaxQuant or Proteios version), nor the paths of the input data and design files, alongside the imported data. The `inputFormat` value that identifies the source format is used only to parse the file and is not stored in the output object or written results. Therefore the criterion is not met.

# Defects noticed

- `setupRawDataObject` reads the raw data with `header=FALSE` and then assigns the first row as column names, i.e. inserts column names where none were provided, without a diagnostic message (G2.9), even though the vignette presents the input as having a header row. See [R/inputVerification.R#L90-L92](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L90-L92).
- The `SummarizedExperiment` produced by `setupRawDataObject` keeps only sample/group column names in its metadata, so the source file and source software information that the vignette and README describe as part of the input are not retained on the object. See [R/inputVerification.R#L101-L107](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L101-L107).

# Not run

- None of the tool's code was installed, loaded or executed; tests were read, not run.
- The Bioconductor build-status badges and the external web-server links in the README (`quantitativeproteomics.org/normalyzerde`) were not checked; only the pinned commit's local repository content was inspected.
- The README's input-format help page (`https://quantitativeproteomics.org/normalyzerde/help`) is external and was not fetched, so any input formats described only there could not be verified.
