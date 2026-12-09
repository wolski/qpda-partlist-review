---
title: "deprot — IO: AI-assisted part review"
author: "wolski (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: deprot
  part: io
  components:
    - name: DEprot
      repository: https://github.com/sebastian-gregoricchio/DEprot
      version: aadef39325590ac0bb627adf658de331054ec857
      commit: aadef39325590ac0bb627adf658de331054ec857
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: IO-STD-INPUT
      verdict: "✓"
      reason: "Input types are checked, diagnostic messages are issued for transformations/removals, and feature and sample identifiers are made unique with warnings. See 1."
    - criterion: IO-STD-OUTPUT
      verdict: "✓"
      reason: "Returned and written types and structures are documented in @return and tested for class, dimensions and column names; export.report auto-appends the .html suffix. See 2."
    - criterion: IO-PRV-SOURCE
      verdict: "✗"
      reason: "The object records the normalization method (which names the source tool in some readers) but not the source software version or the input file path. See 3."
  features:
    - label: reads DIA-NN output
      status: "found"
      implementation: "import.external(source = \"diann\" | \"diann.matrix\")"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L169-L179"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L3-L77"
    - label: reads MaxQuant output
      status: "found"
      implementation: "import.external(source = \"maxquant\")"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L197-L200"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L69"
    - label: reads FragPipe output
      status: "found"
      implementation: "import.external(source = \"fragpipe\")"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L193-L195"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L68"
    - label: reads Spectronaut output
      status: "found"
      implementation: "import.external(source = \"spectronaut\" | \"spectronaut.pivot\")"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L181-L191"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L66-L67"
    - label: reads AlphaDIA output
      status: "not found"
    - label: reads a generic long or wide table
      status: "found"
      implementation: "import.external(source = \"generic\") and load.counts2(counts = <matrix/data.frame>)"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L207"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L42-L44"
    - label: writes an analysis-ready container (e.g. SummarizedExperiment, AnnData)
      status: "found"
      implementation: "export.external(format = \"SummarizedExperiment\") and the as.SummarizedExperiment / as.QFeatures / as.MSnSet aliases"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.external.R#L89-L185"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.external.R#L1-L87"
  new_features:
    - label: reads MSstats/MSstatsTMT output
      implementation: "import.msstats(object = <MSstats dataProcess()/proteinSummarization() output>)"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.msstats.R#L90-L143"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.msstats.R#L1-L88"
    - label: reads Proteome Discoverer output
      implementation: "import.external(source = \"proteome.discoverer\")"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L202-L205"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L70"
    - label: writes tabular results to a folder
      implementation: "export.analyses(DEprot.analyses.object, output.folder = ...)"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.analyses.R#L39-L76"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.analyses.R#L1-L36"
  defects: []
  not_run:
    - "The actual intensity scale (linear vs log2) of the external-tool quantity columns (e.g. DIA-NN PG.MaxLFQ, Spectronaut PG.Quantity) could not be verified from the repository alone; it depends on the external tools' conventions and the tool is never executed."
    - "Tests were read but not run; they were used only as evidence that behaviours are asserted."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: deprot
> Part: io
> Components, each to be cloned at the given version:
> - DEprot: https://github.com/sebastian-gregoricchio/DEprot at aadef39325590ac0bb627adf658de331054ec857
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from "local plugin" (no repository URL recorded).

# Method

- Components cloned: DEprot at aadef39325590ac0bb627adf658de331054ec857.
- Commands run, verbatim, with their exit status:
  - `git init -q src/deprot && git -C src/deprot fetch -q --depth 1 https://github.com/sebastian-gregoricchio/DEprot aadef39325590ac0bb627adf658de331054ec857 && git -C src/deprot checkout -q --detach FETCH_HEAD && git -C src/deprot rev-parse HEAD` → exit 0, printed `aadef39325590ac0bb627adf658de331054ec857`.
  - Read-only inspection: `ls`, `nl -ba`, `grep -n`, `grep -rni`, `rg`, `find`, `head`, `sed -n`, `date`.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repository were modified.

# Headline

DEprot's IO part is a single-entry-point import/export layer: `import.external()` parses DIA-NN, MaxQuant, FragPipe, Spectronaut and Proteome Discoverer reports (and a generic wide table) into a `DEprot` S4 object, `load.counts2()` builds the object from a generic matrix, and `export.external()` writes analysis-ready containers (SummarizedExperiment, QFeatures, MSnSet, EList, list). Input validation and output documentation/testing are in place; the provenance criterion is not met because neither the source software version nor the input file path is recorded with the imported data.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| IO-STD-INPUT | ✓ | Input types are checked, diagnostic messages are issued for transformations/removals, and feature and sample identifiers are made unique with warnings. See 1. |
| IO-STD-OUTPUT | ✓ | Returned and written types and structures are documented in @return and tested for class, dimensions and column names; export.report auto-appends the .html suffix. See 2. |
| IO-PRV-SOURCE | ✗ | The object records the normalization method (which names the source tool in some readers) but not the source software version or the input file path. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| reads DIA-NN output | found | [import.external(source="diann"/"diann.matrix")](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L169-L179), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L3-L77) |
| reads MaxQuant output | found | [import.external(source="maxquant")](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L197-L200), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L69) |
| reads FragPipe output | found | [import.external(source="fragpipe")](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L193-L195), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L68) |
| reads Spectronaut output | found | [import.external(source="spectronaut"/"spectronaut.pivot")](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L181-L191), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L66-L67) |
| reads AlphaDIA output | not found | |
| reads a generic long or wide table | found | [import.external(source="generic") and load.counts2](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L207), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L42-L44) |
| writes an analysis-ready container (e.g. SummarizedExperiment, AnnData) | found | [export.external(format="SummarizedExperiment")](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.external.R#L89-L185), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.external.R#L1-L87) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| reads MSstats/MSstatsTMT output | [import.msstats(object = <MSstats output>)](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.msstats.R#L90-L143) |
| reads Proteome Discoverer output | [import.external(source="proteome.discoverer")](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L202-L205) |
| writes tabular results to a folder | [export.analyses(DEprot.analyses.object, output.folder = ...)](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.analyses.R#L39-L76) |

# Details

## 1. IO-STD-INPUT: Inputs are checked for length and type, with diagnostic messages, and feature/sample identifiers are checked for uniqueness

The IO entry points validate their inputs. `load.counts2()` stops when `counts`, `metadata`, `data.type` or `log.base` are missing, requires `counts` to be a matrix or data.frame (stopping otherwise), requires `metadata` to be a data.frame/matrix/character path, and restricts `data.type` to an explicit set of values. `import.external()` requires `file`, restricts `source`, `summarization` and `install.missing` with `match.arg`, and each reader stops when the expected identifier or quantity column is absent. Diagnostic messages (G2.9) are issued for type/scale conversions and removals: linear counts are log2-transformed with a message, columns are reordered to match the metadata, all-NA rows are removed with a count, sample names are cleaned, and samples absent from the metadata are discarded with a message.

Uniqueness (EA2.1) is affirmed at pre-processing: duplicate protein row names are made unique with `make.unique` and a warning; duplicated sample names in the imported object are made unique with a warning; duplicated protein IDs in a `protein.info` table stop the call. The length/dimension consistency of the tabular inputs is checked by requiring the count-column names to equal the metadata `column.id` values exactly (G2.0, applied to the tabular inputs).

- [load.counts2() input checks](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/load.counts2.R#L55-L100)
- [import.external() argument checks and match.arg](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L140-L155)
- [uniqueness of protein row names and sample names](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/load.counts2.R#L62-L84)
- [sample-name de-duplication in the import finalizer](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/internal_functions.import.R#L433-L436)
- [duplicate protein IDs in protein.info stop](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/internal_functions.protein.info.R#L155-L162)

## 2. IO-STD-OUTPUT: The types and structure of returned or written results are documented and tested

Each entry point documents its return type and structure in the `@return` and the `@details`: `import.external()` and `import.msstats()` return a `DEprot` S4 vector, and `export.external()` returns the object of the class indicated by `format`. The tests assert the expected classes, dimensions and column names of the returned objects (EA6.0): `expect_s4_class(dpo, "DEprot")`, `nrow`/`ncol` of the count matrix, `sort(colnames(...))`, and for the exported containers `expect_s4_class(se, "SummarizedExperiment")` together with `ncol(se)` and `ncol(rowData(se))`. Return types are consistent with input types (EA4.0): the numeric count matrices stay numeric throughout the import and are placed in the numeric matrix slots of the object. For file output, `export.report()` auto-appends a `.html` extension when the `output.file` argument lacks one (G4.0).

- [export.external() @return and @details](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.external.R#L1-L87)
- [import.external() @return](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L77)
- [export.report() auto .html suffix](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.report.R#L762-L765)
- [tests asserting class, dimensions and column names of imports](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-import.external.R#L21-L35)
- [tests asserting class and dimensions of exported containers](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-export.R#L66-L76)

## 3. IO-PRV-SOURCE: The source software, its version and the input files are recorded with the imported data

The `DEprot` object carries slots for `normalization.method`, `imputation.method`, `randomization.method`, `log.base` and `log.transformed`, but no slot for the source software, its version, or the input file. The readers encode the source tool into the `normalization.method` string (e.g. `"DIA-NN + MaxLFQ (iq) on 'Precursor.Normalised'"`, `"MaxQuant 'LFQ intensity'"`, `"Spectronaut 'PG.Quantity' (pivot export)"`), so the tool name is recoverable in some cases, but neither the software version nor the input file path is stored anywhere in the object or in the exported metadata. The export metadata records `DEprot.version`, the log base and the normalization/imputation methods, but no external-tool version and no input file. Because the criterion requires all of source software, its version and the input files to be recorded, and the last two are absent, the criterion is not met.

- [DEprot slots (no source/version/file slot)](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/classes.and.methods.R#L27-L45)
- [source tool name encoded in normalization.method](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L390-L406)
- [export metadata list (no external-tool version or input file)](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/internal_functions.export.R#L241-L254)

# Defects noticed

none

# Not run

- The actual intensity scale (linear vs log2) of the external-tool quantity columns (e.g. DIA-NN PG.MaxLFQ, Spectronaut PG.Quantity) could not be verified from the repository alone; it depends on the external tools' conventions and the tool is never executed.
- Tests were read but not run; they were used only as evidence that behaviours are asserted.
