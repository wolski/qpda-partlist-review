---
title: "deprot — IO: AI-assisted part review"
author: "qpda partlist review (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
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
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: IO-STD-INPUT
      verdict: "✓"
      reason: "Entry points assert types, lengths and ID uniqueness with diagnostic messages; uniqueness is enforced (make.unique or stop) and tested. See 1."
    - criterion: IO-STD-OUTPUT
      verdict: "✓"
      reason: "Return types and the DEprot slot structure are documented, and the tests assert classes, dimensions and slot contents of imported and exported results. See 2."
    - criterion: IO-PRV-SOURCE
      verdict: "✗"
      reason: "The tool and quantity column are recorded in the normalization.method slot, but the input file path and the source software version are not recorded anywhere in the imported object. See 3."
  features:
    - label: reads DIA-NN output
      status: "found"
      implementation: "import.external(source = \"diann\") for the long main report (tsv/parquet) and import.external(source = \"diann.matrix\") for the matrix exports"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L362-L427 and https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L442-L483"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L3-L18 and https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2838-L2847"
    - label: reads MaxQuant output
      status: "found"
      implementation: "import.external(source = \"maxquant\") reading proteinGroups.txt"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L706-L751"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L3-L18 and https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2845"
    - label: reads FragPipe output
      status: "found"
      implementation: "import.external(source = \"fragpipe\") reading combined_protein.tsv / combined_peptide.tsv"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L636-L690"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L3-L18 and https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2844"
    - label: reads Spectronaut output
      status: "found"
      implementation: "import.external(source = \"spectronaut\") for long reports and import.external(source = \"spectronaut.pivot\") for pivot exports"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L504-L570 and https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L586-L621"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L3-L18 and https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2842-L2843"
    - label: reads AlphaDIA output
      status: "not found"
    - label: reads a generic long or wide table
      status: "unclear"
      implementation: "import.external(source = \"generic\", id.column = ..., sample.columns = ...)"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L834-L859"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2847"
      note: "The generic reader only accepts a wide table (an ID column plus explicit sample columns); there is no reader for a generic long table — long-format parsing exists only inside the tool-specific readers (diann, spectronaut) that require recognized column names. The row asks for long or wide, so the code only partly matches."
    - label: writes an analysis-ready container (e.g. SummarizedExperiment, AnnData)
      status: "found"
      implementation: "export.external(format = \"SummarizedExperiment\" | \"QFeatures\" | \"MSnSet\" | \"EList\" | \"list\"), with shortcuts as.SummarizedExperiment(), as.QFeatures(), as.MSnSet()"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.external.R#L89-L185 and https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.external.R#L210-L269"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.external.R#L1-L56 and https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2947-L2985"
  new_features:
    - label: "reads Proteome Discoverer output"
      implementation: "import.external(source = \"proteome.discoverer\")"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L767-L821"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2846"
    - label: "reads MSstats / MSstatsTMT summarized objects"
      implementation: "import.msstats(object = ...)"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.msstats.R#L90-L120"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2894-L2930"
    - label: "precursor-to-protein summarization on import (MaxLFQ via iq, sum, median)"
      implementation: "import.external(summarization = \"maxlfq\" | \"sum\" | \"median\" | \"none\")"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/internal_functions.import.R#L317-L373"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2851"
    - label: "writes analysis results to a folder of files"
      implementation: "export.analyses()"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.analyses.R#L39-L120"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2083-L2090"
    - label: "writes an HTML QC and analysis report"
      implementation: "export.report()"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.report.R#L1-L74"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2092-L2096"
  defects:
    - summary: "The overview vignette documents reader shortcuts read.diann(), read.diann.matrix(), read.spectronaut(), read.fragpipe() and read.maxquant() that call import.external(), but no such exported functions exist in R/ or NAMESPACE — only the internal .read.* helpers."
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2884-L2890"
    - summary: "test-load.counts2.R names its first test 'errors are returned if the table is not numeric' but passes an iris data.frame; the error it provokes comes from the missing/invalid row names and metadata mismatch checks, not from a numeric-type check, so non-numeric count values are not actually exercised."
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-load.counts2.R#L2-L10"
  not_run:
    - "Nothing was installed or executed; the test files were read, not run, so the assertions were not observed passing."
    - "The MaxLFQ roll-up path (optional package iq) and the .parquet reader path (nanoparquet/arrow) were only read in source; they were not exercised."
    - "The read.*() shortcuts claimed by the vignette could not be exercised; their absence was established by searching R/ and NAMESPACE at the checked-out commit."
    - "Real DIA-NN, Spectronaut, FragPipe, MaxQuant and Proteome Discoverer report files were not read; only the fixture-based tests describing expected parsing were consulted."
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

qpda-review, from local plugin (skills/qpda-review under <repository>).

# Method

- Components cloned: DEprot at aadef39325590ac0bb627adf658de331054ec857 (`git init -q src/DEprot && git -C src/DEprot fetch -q --depth 1 https://github.com/sebastian-gregoricchio/DEprot aadef39325590ac0bb627adf658de331054ec857 && git -C src/DEprot checkout -q --detach FETCH_HEAD`, exit 0; `git -C src/DEprot rev-parse HEAD` → aadef39325590ac0bb627adf658de331054ec857, exit 0)
- Commands run: read-only inspection only — `ls`, `find`, `wc`, `grep`/`rg -n`, `nl -ba`, `sed -n`, `head` on the clone; all exited 0 except two `grep` calls that returned no matches (exit 1), which established the absence of AlphaDIA support and of exported `read.*` shortcuts.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

DEprot's IO part is centred on `import.external()`, which reads DIA-NN, Spectronaut, FragPipe, MaxQuant and Proteome Discoverer reports (long and wide, tsv/csv/parquet), pivots or rolls them up to a proteins-by-samples matrix, and builds a `DEprot` S4 object through `load.counts2()`; on the writing side `export.external()` converts the object to SummarizedExperiment, QFeatures, MSnSet, EList or a plain list. Input checking, uniqueness enforcement and testing of the returned structures are solid, so IO-STD-INPUT and IO-STD-OUTPUT pass. Provenance is the weak point: the object records the source tool and quantity column in `normalization.method`, but neither the input file nor the software version travels with the imported data (IO-PRV-SOURCE ✗).

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| IO-STD-INPUT | ✓ | Types, lengths and identifier uniqueness are asserted with diagnostic messages at every entry point. See 1. |
| IO-STD-OUTPUT | ✓ | Return types and object structure are documented and the tests assert classes, dimensions and slot contents. See 2. |
| IO-PRV-SOURCE | ✗ | The tool and quantity are recorded, but the input file and software version are not stored with the data. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| reads DIA-NN output | found | [import.external(source = "diann" / "diann.matrix")](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L362-L493), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2838-L2847) |
| reads MaxQuant output | found | [import.external(source = "maxquant")](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L706-L751), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2845) |
| reads FragPipe output | found | [import.external(source = "fragpipe")](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L636-L690), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2844) |
| reads Spectronaut output | found | [import.external(source = "spectronaut" / "spectronaut.pivot")](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L504-L621), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2842-L2843) |
| reads AlphaDIA output | not found | |
| reads a generic long or wide table | unclear | Generic reader exists for wide tables only ([.read.generic](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L834-L859)); no reader for a generic long table |
| writes an analysis-ready container (e.g. SummarizedExperiment, AnnData) | found | [export.external()](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.external.R#L89-L185), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2947-L2985) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| reads Proteome Discoverer output | [import.external(source = "proteome.discoverer")](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L767-L821) |
| reads MSstats / MSstatsTMT summarized objects | [import.msstats()](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.msstats.R#L90-L120) |
| precursor-to-protein summarization on import (MaxLFQ via iq, sum, median) | [import.external(summarization = ...)](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/internal_functions.import.R#L317-L373) |
| writes analysis results to a folder of files | [export.analyses()](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.analyses.R#L39-L120) |
| writes an HTML QC and analysis report | [export.report()](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.report.R#L1-L74) |

# Details

## 1. IO-STD-INPUT: input checks, diagnostics and identifier uniqueness

`import.external()` validates its discrete arguments with `match.arg` (`source`, `summarization`, `install.missing`, [R/import.external.R L145-L154](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L145-L154)), checks that the file exists and dispatches on its extension (`.read.table.any`, [R/internal_functions.import.R L102-L125](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/internal_functions.import.R#L102-L125)), and validates user-supplied column names against the file, listing the available columns on failure (`.pick.column`, [R/internal_functions.import.R L167-L186](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/internal_functions.import.R#L167-L186)).

Identifier uniqueness is enforced, not merely checked: duplicated sample names trigger a warning and `make.unique` (`.finalize.import`, [R/internal_functions.import.R L434-L435](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/internal_functions.import.R#L434-L435)); duplicated protein IDs in wide reports are made unique in `.wide.to.matrix` ([R/internal_functions.import.R L290](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/internal_functions.import.R#L290)); duplicated protein IDs in the `protein.info` annotation stop with the offending IDs listed ([R/internal_functions.protein.info.R L155-L157](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/internal_functions.protein.info.R#L155-L157), tested in [test-load.counts2.R L136-L149](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-load.counts2.R#L136-L149)). `load.counts2()` checks missing arguments, the counts/metadata types, row-name presence, and that the counts columns match the metadata `column.id`, with diagnostic messages that print both ID sets on mismatch ([R/load.counts2.R L56-L96](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/load.counts2.R#L56-L96), [L160-L169](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/load.counts2.R#L160-L169)). Metadata/counts reconciliation in `.finalize.import` stops and names the mismatching samples ([R/internal_functions.import.R L470-L494](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/internal_functions.import.R#L470-L494)). Conversions that lose or change information (zeros to NA, sample-name cleaning, removal of all-NA rows, log-base rescaling) are reported with messages or warnings, and the corresponding behaviours are tested in [test-import.internals.R](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-import.internals.R#L96-L124) and [test-import.external.R L194-L246](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-import.external.R#L194-L246). This meets G2.0, G2.1, G2.9 and EA2.1 for the part's main entry points.

## 2. IO-STD-OUTPUT: documented and tested output types and structure

The return type is documented at every entry point: `@return A DEprot object (S4 vector)` in `load.counts2`, `import.external` and `import.msstats`, and `@return An object of the class indicated by format` in `export.external` ([R/export.external.R L56](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.external.R#L56)). The structure of the returned object is documented slot by slot in the `DEprot` class definition ([R/classes.and.methods.R L4-L45](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/classes.and.methods.R#L4-L45)), and `export.external` documents the assay naming, ordering and re-indexing rules ([R/export.external.R L34-L54](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.external.R#L34-L54)).

The tests assert these structures: imported objects are checked for S4 class, matrix dimensions and slot contents (`expect_s4_class`, `expect_equal(nrow/ncol ...)`, which slot was filled) in [test-import.external.R L21-L107](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-import.external.R#L21-L107), [test-import.readers.R L8-L51](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-import.readers.R#L8-L51) and [test-import.msstats.R L7-L16](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-import.msstats.R#L7-L16); `load.counts2` outputs are tested for slot alignment with the annotation ([test-load.counts2.R L86-L133](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-load.counts2.R#L86-L133)); the exported containers are tested for class, column count and assay selection in [test-export.R L66-L156](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-export.R#L66-L156), and the folder written by `export.analyses` for its structure and key files ([test-export.R L6-L33](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-export.R#L6-L33)). Files written by `export.analyses` carry explicit, function-generated suffixes (`.tsv`, `.pdf`, `.Rds`), so G4.0's suffix concern does not bite. EA4.0 and EA6.0 are met for the part's documented results.

## 3. IO-PRV-SOURCE: source software, version and input files are not recorded

What is recorded: each reader writes a descriptive string into the `normalization.method` slot naming the tool and the quantity column used (e.g. `"DIA-NN 'PG.MaxLFQ'"`, `"MaxQuant 'LFQ intensity'"` — [R/import.external.R L415-L427](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L415-L427), [L745-L750](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L745-L751)), and `.finalize.import` passes it to `load.counts2` ([R/internal_functions.import.R L505-L536](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/internal_functions.import.R#L505-L536)); `log.base` and the data type are stored as slots too.

What is not recorded: the `DEprot` class has no slot for the input file path or for the quantification software version ([R/classes.and.methods.R L27-L45](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/classes.and.methods.R#L27-L45)), and neither `import.external` nor `.finalize.import` stores the `file` argument anywhere in the returned object. The only place a software version can appear is `generate.mm(quantification.software = ...)`, which is a free-text string the user types for the Materials-and-Methods paragraph ([R/generate.mm.R L19-L20](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/generate.mm.R#L19-L20)), not a record attached to the imported data. The criterion asks that the source software, its version and the input files be recorded with the imported data; only the tool name (partly) is, so the verdict is ✗.

# Defects noticed

- The overview vignette documents reader shortcuts `read.diann()`, `read.diann.matrix()`, `read.spectronaut()`, `read.fragpipe()` and `read.maxquant()` that "simply call `import.external()`", and shows a `read.fragpipe()` example ([vignettes/articles/DEprot.overview.vignette.Rmd L2884-L2890](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2884-L2890)), but a search of `R/` and `NAMESPACE` at this commit finds no such functions — only the internal `.read.*` helpers dispatched inside `import.external()`. Documentation claims an API that does not exist.
- [tests/testthat/test-load.counts2.R L2-L10](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-load.counts2.R#L2-L10) is titled "errors are returned if the table is not numeric" but passes `iris` as `counts`; the expected error arises from the row-name/metadata checks rather than any numeric-type validation of the count values, so the documented behaviour it names is not what is asserted.

# Not run

- Nothing was installed or executed; the test files were read, not run, so the assertions were not observed passing.
- The MaxLFQ roll-up path (optional package `iq`) and the `.parquet` reader path (`nanoparquet`/`arrow`) were only read in source; they were not exercised.
- The `read.*()` shortcuts claimed by the vignette could not be exercised; their absence was established by searching `R/` and `NAMESPACE` at the checked-out commit.
- Real DIA-NN, Spectronaut, FragPipe, MaxQuant and Proteome Discoverer report files were not read; only the fixture-based tests describing expected parsing were consulted.