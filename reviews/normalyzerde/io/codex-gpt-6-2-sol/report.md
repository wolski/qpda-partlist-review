---
title: "normalyzerde — IO: AI-assisted part review"
author: "Codex (AI-assisted, Codex / GPT-6)"
date: 2026-12-08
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
  harness: Codex
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: "IO-STD-INPUT"
      verdict: "✗"
      reason: "Sample labels and selected input dimensions are checked, but input argument type and length assertions and conversion diagnostics are incomplete. See 1."
    - criterion: "IO-STD-OUTPUT"
      verdict: "✗"
      reason: "The import test checks selected contents and names, but does not assert full output types or structure, and custom normalization filenames are used as supplied. See 2."
    - criterion: "IO-PRV-SOURCE"
      verdict: "✗"
      reason: "Imported objects omit the quantification software, its version and the input file paths. See 3."
  features:
    - label: "reads DIA-NN output"
      status: "not found"
    - label: "reads MaxQuant output"
      status: "found"
      implementation: "normalyzer(inputFormat = \"maxquantpep\" or \"maxquantprot\"), setupRawDataObject() with either format"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/preparsers.R#L14-L48"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/loadData.Rd#L12-L21"
    - label: "reads FragPipe output"
      status: "not found"
    - label: "reads Spectronaut output"
      status: "not found"
    - label: "reads AlphaDIA output"
      status: "not found"
    - label: "reads a generic long or wide table"
      status: "found"
      implementation: "normalyzer(inputFormat = \"default\"), setupRawDataObject(inputFormat = \"default\"), normalyzerDE(), setupRawContrastObject()"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L274-L297"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L41-L56"
    - label: "writes an analysis-ready container (e.g. SummarizedExperiment, AnnData)"
      status: "unclear"
      implementation: "setupRawDataObject(), setupRawContrastObject()"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L86-L107"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/setupRawDataObject.Rd#L32-L38"
      note: "The import helpers return an analysis-ready SummarizedExperiment in memory. The documented pipeline writes tabular files and reports, with no dedicated container export identified."
  new_features:
    - label: "reads Proteois output"
      implementation: "normalyzer(inputFormat = \"proteios\"), setupRawDataObject(inputFormat = \"proteios\")"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/preparsers.R#L2-L12"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/setupRawDataObject.Rd#L17-L23"
    - label: "writes raw and normalized quantification tables"
      implementation: "normalyzer(), writeNormalizedDatasets()"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/outputUtils.R#L36-L90"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/writeNormalizedDatasets.Rd#L17-L37"
    - label: "writes a quantification table annotated with differential expression results"
      implementation: "normalyzerDE()"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L306-L316"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L113-L115"
  defects:
    - summary: "setupRawDataObject() documents zeroToNA but does not use it."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L74-L107"
    - summary: "The NormalyzerResults documentation describes the normalizations slot as a SummarizedExperiment, while the class declares a list."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L8-L20"
    - summary: "The normalyzer() argument documentation describes dataPath as an output directory, but the function passes it to the input loader."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L22-L28"
  not_run:
    - "Runtime behavior, generated files and test outcomes were not verified. The skill requires a source-only review, so the package, its dependencies, examples and tests were not installed or run."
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

qpda-review, from local plugin.

# Method

- Components cloned: NormalyzerDE at `172959e0bd190b656dd78f94e7cf3799df61f06d`.
- Commands run, verbatim, with their exit status:

  - `cat .agents/skills/qpda-review/SKILL.md; ls -a` (exit 0)
  - `git init -q src/NormalyzerDE` (exit 0)
  - `cat .agents/skills/qpda-review/references/report-template.md` (exit 0)
  - `rg -n -A 75 '^  - id: io|^  io:' .agents/skills/qpda-review/references/partlist.yaml` (exit 0)
  - `git -C src/NormalyzerDE fetch -q --depth 1 https://github.com/ComputationalProteomics/NormalyzerDE 172959e0bd190b656dd78f94e7cf3799df61f06d` (exit 0)
  - `rg -n 'G2\.0|G2\.1|G2\.9|G4\.0|EA2\.1|EA4\.0|EA6\.0' .agents/skills/qpda-review/references/standards` (exit 0)
  - `head -30 harness.log` (exit 0)
  - `git -C src/NormalyzerDE checkout -q --detach FETCH_HEAD` (exit 0)
  - `sed -n '180,190p;284,287p;441,447p' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `sed -n '111,125p;217,224p;293,302p' .agents/skills/qpda-review/references/standards/eda.md` (exit 0)
  - `git -C src/NormalyzerDE rev-parse HEAD` (exit 0)
  - `rg --files src/NormalyzerDE` (exit 0)
  - `rg -in 'DIA-NN|DIANN|MaxQuant|FragPipe|Spectronaut|AlphaDIA|SummarizedExperiment|AnnData|read\.table|read\.delim|write\.table' src/NormalyzerDE -g '*.R' -g '*.Rd' -g '*.md' -g '*.Rmd'` (exit 0)
  - `sed -n '284,291p' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `nl -ba src/NormalyzerDE/R/inputVerification.R` (exit 0)
  - `nl -ba src/NormalyzerDE/R/preparsers.R` (exit 0)
  - `nl -ba src/NormalyzerDE/R/outputUtils.R` (exit 0)
  - `nl -ba src/NormalyzerDE/tests/testthat/test_inputVerification.R` (exit 0)
  - `nl -ba src/NormalyzerDE/NAMESPACE` (exit 0)
  - `nl -ba src/NormalyzerDE/tests/testthat/test_preparsers.R` (exit 0)
  - `nl -ba src/NormalyzerDE/R/NormalyzerDE.R` (exit 0)
  - `rg -n '^|^$' src/NormalyzerDE/R/inputVerification.R -m 360` (exit 0)
  - `nl -ba src/NormalyzerDE/man/setupRawDataObject.Rd` (exit 0)
  - `rg -n 'normalyzer\(|normalyzerDE\(|writeNormalizedDatasets|expect_' src/NormalyzerDE/tests` (exit 0)
  - `rg -n 'output|tab-separated|Proteois|MaxQuant|setupRawDataObject' src/NormalyzerDE/README.md src/NormalyzerDE/vignettes/vignette.Rmd` (exit 0)
  - `grep -n -A 23 '^loadRawDataFromFile' src/NormalyzerDE/R/inputVerification.R` (exit 0)
  - `grep -n -A 26 '^verifyValidNumbers' src/NormalyzerDE/R/inputVerification.R` (exit 0)
  - `rg -n 'generateAnnotatedMatrix|metadata|stat_table|submitted_rawdata|read.csv' src/NormalyzerDE/R/NormalyzerStatistics.R src/NormalyzerDE/tests src/NormalyzerDE/vignettes/vignette.Rmd` (exit 0)
  - `grep -n -B 6 -A 10 'Alternatively the data' src/NormalyzerDE/vignettes/vignette.Rmd` (exit 0)
  - `nl -ba src/NormalyzerDE/man/writeNormalizedDatasets.Rd` (exit 0)
  - `git -C src/NormalyzerDE status --short` (exit 0)
  - `grep -n -A 26 '^##.*Input\|^###.*Input\|^NormalyzerDE expects\|^The input' src/NormalyzerDE/vignettes/vignette.Rmd` (exit 0)
  - `rg -n -A 17 -B 3 'normalizations="|normalizations =|@slot normalizations' src/NormalyzerDE/R/NormalyzerResults.R` (exit 0)
  - `rg -n -i 'dia[-_ ]?nn|maxquant|fragpipe|spectronaut|alphadia|saveRDS|saveHDF5|writeH5AD|source.version|inputFormat' src/NormalyzerDE -g '!*.tsv' -g '!*.txt' -g '!*.csv'` (exit 0)

  - `cat report.md` (exit 0)
  - `grep -n -A 9 '^\\item{inputFormat}' src/NormalyzerDE/man/loadData.Rd` (exit 0)
  - `grep -n -B 2 -A 5 'The resulting statistics' src/NormalyzerDE/README.md` (exit 0)

- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

NormalyzerDE reads generic wide quantification tables and has dedicated MaxQuant peptide, MaxQuant protein-group and Proteois formats. It returns imported data as a `SummarizedExperiment` and writes raw, normalized and differential expression tables. The review found gaps in input validation, output contracts and source provenance.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| IO-STD-INPUT | ✗ | Sample labels and selected input dimensions are checked, but input argument type and length assertions and conversion diagnostics are incomplete. See 1. |
| IO-STD-OUTPUT | ✗ | The import test checks selected contents and names, but does not assert full output types or structure, and custom normalization filenames are used as supplied. See 2. |
| IO-PRV-SOURCE | ✗ | Imported objects omit the quantification software, its version and the input file paths. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| reads DIA-NN output | not found |  |
| reads MaxQuant output | found | [normalyzer(inputFormat = "maxquantpep" or "maxquantprot"), setupRawDataObject() with either format](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/preparsers.R#L14-L48), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/loadData.Rd#L12-L21) |
| reads FragPipe output | not found |  |
| reads Spectronaut output | not found |  |
| reads AlphaDIA output | not found |  |
| reads a generic long or wide table | found | [normalyzer(inputFormat = "default"), setupRawDataObject(inputFormat = "default"), normalyzerDE(), setupRawContrastObject()](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L274-L297), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L41-L56) |
| writes an analysis-ready container (e.g. SummarizedExperiment, AnnData) | unclear | [setupRawDataObject(), setupRawContrastObject()](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L86-L107), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/setupRawDataObject.Rd#L32-L38). The import helpers return an analysis-ready SummarizedExperiment in memory. The documented pipeline writes tabular files and reports, with no dedicated container export identified. |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| reads Proteois output | [normalyzer(inputFormat = "proteios"), setupRawDataObject(inputFormat = "proteios")](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/preparsers.R#L2-L12), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/setupRawDataObject.Rd#L17-L23) |
| writes raw and normalized quantification tables | [normalyzer(), writeNormalizedDatasets()](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/outputUtils.R#L36-L90), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/writeNormalizedDatasets.Rd#L17-L37) |
| writes a quantification table annotated with differential expression results | [normalyzerDE()](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L306-L316), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L113-L115) |

# Details

## 1. IO-STD-INPUT: Input validation and identifiers

The shared design validator reports missing header fields, unmatched sample labels, mismatched selected-column counts and duplicate sample labels. The normalization pipeline checks numeric field syntax and reports offending values and row numbers. The MaxQuant preparser reports missing annotation columns and lists the headers it received.

The import helpers lack explicit scalar type and length assertions for options such as file paths and the sample-column selector. Design-column coercions and MaxQuant header rewriting occur without conversion diagnostics. The design checks apply uniqueness to sample labels. Feature annotations are carried through as row metadata with no designated unique feature index checked at import.

- [Design-to-data matching and uniqueness checks](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L393-L438)
- [Numeric field diagnostics](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L307-L332)
- [Design loader and column coercions](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L48-L66)
- [MaxQuant parsing, header rewriting and diagnostics](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/preparsers.R#L14-L48)
- [File import interfaces and construction](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L86-L107)

## 2. IO-STD-OUTPUT: Output types, structure and filenames

The raw import manual describes a `SummarizedExperiment` containing data, design and annotations. The generic import test compares design and row annotations, assay sums after numeric coercion and assay column names. It does not assert the original assay type, container class or full dimensions. The raw loader converts the mixed annotation and quantification table to a matrix before separating the assay, so the import interface does not guarantee a numeric assay at this stage.

The normalization writer documents names and optional columns. The differential expression pipeline writes an annotated TSV with a fixed suffix. No writer test was found that reads back the files and asserts their dimensions, column names and types. The normalization writer applies default `.txt` names and concatenates supplied `normSuffix` and `rawdataName` directly, so it does not add an extension to a custom name without one.

- [Raw import return contract](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/setupRawDataObject.Rd#L32-L38)
- [Generic matrix read](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L274-L295)
- [Raw assay and annotation construction](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L91-L107)
- [Generic import test assertions](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_inputVerification.R#L22-L41)
- [Normalization writer documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/writeNormalizedDatasets.Rd#L6-L37)
- [Normalization table name and assembly](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/outputUtils.R#L29-L51)
- [Raw table name and output format](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/outputUtils.R#L72-L90)
- [Differential expression table and filename](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L306-L316)

## 3. IO-PRV-SOURCE: Quantification source metadata

The file-based normalization import receives the quantification and design paths and the input format. It constructs the assay, row annotations and design with metadata holding only the sample and group column names. The contrast importer keeps only the sample-column name in metadata. Neither stores the quantification software, its version or the two input paths. The version message identifies NormalyzerDE itself.

- [Normalization import metadata](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L86-L107)
- [Contrast import metadata](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L121-L152)
- [NormalyzerDE version message and call to the importer](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L115-L127)

# Defects noticed

- `setupRawDataObject()` documents zero replacement via `zeroToNA` but does not use that argument. Downstream `preprocessData()` replaces zeros independently of the flag. [Import documentation and implementation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L74-L107), [Zero replacement](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L449-L460)
- The `NormalyzerResults` documentation describes the `normalizations` slot as a `SummarizedExperiment`, while the slot is declared as a list. [Slot documentation and declaration](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L8-L20)
- The `normalyzer()` documentation describes `dataPath` as an output directory. The implementation passes it to the raw data importer. [Parameter documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L22-L28), [Import call](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L123-L128)

# Not run

- Runtime behavior, generated files and test outcomes were not verified. The skill requires a source-only review, so the package, its dependencies, examples and tests were not installed or run.
