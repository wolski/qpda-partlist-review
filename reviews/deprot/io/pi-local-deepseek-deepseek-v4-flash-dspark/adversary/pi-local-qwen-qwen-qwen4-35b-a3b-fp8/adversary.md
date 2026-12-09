---
title: "deprot — IO: adversary review"
author: "wolski (AI-assisted, pi 1.8.0 / Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: deprot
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
      reason: "The cited checks, messages, warnings and uniqueness fixes all exist at the cited lines in the documented entry points. See 1."
    - criterion: IO-STD-OUTPUT
      outcome: "confirmed"
      reason: "@return/@details document the written types and the cited tests assert class, dimensions and column names; the .html suffix is appended in export.report. See 2."
    - criterion: IO-PRV-SOURCE
      outcome: "confirmed"
      reason: "The DEprot class has no slot and the export metadata has no field for the source software version or the input file. See 3."
  feature_checks:
    - label: reads DIA-NN output
      outcome: "confirmed"
      reason: "source=\"diann\" and \"diann.matrix\" dispatch to readers that parse DIA-NN columns. See 4."
    - label: reads MaxQuant output
      outcome: "confirmed"
      reason: "source=\"maxquant\" dispatches to .read.maxquant, which requires 'Majority protein IDs'. See 4."
    - label: reads FragPipe output
      outcome: "confirmed"
      reason: "source=\"fragpipe\" dispatches to .read.fragpipe, which parses FragPipe/IonQuant quantity suffixes. See 4."
    - label: reads Spectronaut output
      outcome: "confirmed"
      reason: "source=\"spectronaut\" and \"spectronaut.pivot\" dispatch to the two Spectronaut readers. See 4."
    - label: reads a generic long or wide table
      outcome: "confirmed"
      reason: "source=\"generic\" reads a generic wide table; only the wide half of the label is implemented. See 5."
    - label: writes an analysis-ready container (e.g. SummarizedExperiment, AnnData)
      outcome: "confirmed"
      reason: "export.external builds SummarizedExperiment, QFeatures, MSnSet, EList or a list. See 6."
    - label: reads MSstats/MSstatsTMT output
      outcome: "confirmed"
      reason: "import.msstats converts dataProcess()/proteinSummarization() output; no existing io row covers MSstats. See 7."
    - label: reads Proteome Discoverer output
      outcome: "confirmed"
      reason: "source=\"proteome.discoverer\" dispatches to .read.proteome.discoverer; no existing io row covers it. See 4."
    - label: writes tabular results to a folder
      outcome: "confirmed"
      reason: "export.analyses writes TSV tables and an RDS into output.folder; distinct from the container row. See 8."
  not_run:
    - "Nothing was installed or executed; no test, script or example of DEprot was run, so the behaviours claimed in the report are judged from the source and the test code only."
    - "The intensity scale (linear vs log2) of the external tools' quantity columns could not be checked, as in the report; it is a property of the external tools."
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

# Method

- Components cloned: DEprot at aadef39325590ac0bb627adf658de331054ec857 (`git init`/`fetch --depth 1`/`checkout --detach`, `rev-parse HEAD` prints the same SHA)
- Session read: the session (pi JSONL, 152 lines) shows the reviewer read the qpda-review skill files (`SKILL.md`, `references/partlist.yaml`, `criteria.md`, `features.md`, `report-template.md`, `standards/general.md`, `standards/eda.md`), cloned the repository, then read only: `README.md`, `DESCRIPTION`, `NAMESPACE` (grep), `R/load.counts.R`, `R/load.counts2.R` (1–250 and 250–420), `R/import.external.R` (1–200, 200–320, 362–500, 504–900, 167–220), `R/internal_functions.import.R` (1–120, 120–420, 420–620), `R/import.msstats.R` (1–160), `R/export.external.R` (1–200, 188–280), `R/export.analyses.R` (1–120), `R/internal_functions.export.R` (237–280, 281–330), `R/internal_functions.protein.info.R` (92–200), `R/classes.and.methods.R` (27–80), `R/export.report.R` (1–90, 90–140, 760–800), the tests `test-import.external.R` (1–120, 120–400), `test-export.R` (1–150), `test-load.counts2.R` (1–120), `test-import.readers.R` (1–200), `test-import.msstats.R` (1–80), `vignettes/DEprot.Rmd` (1–120), plus greps for `alphadia`, `source.software|software.version|input.file`, `length(...)`, `.build.*`, `.extract.msstats.table`, and `git status --short` on the clone. Every evidence link in the report falls inside a range the session shows was opened; no cited file was left unopened.
- Session read (cont.): no command installs or runs DEprot; the only non-inspection commands are `pwd`/`ls`, `git --version`, the clone chain, `env | grep PI_`, `pi --version`, `date`, and `ruby`/`python3` one-liners that parse the report's own YAML.
- Prompt check: "passed: the session's first user message equals the rendered prompt".
- One inaccuracy in the report's own Method section: it lists `rg` among the commands run, but the session contains no `rg` invocation (the five `rg ` hits in the JSONL are the substring "grep " and reasoning text). This is an overstatement in the method list, not an evidence link, so it does not change any verdict.

# Headline

All three verdicts are confirmed and none of the nine checked features is a false claim: every cited range at the pinned commit shows the code, message or test the report describes, and every range the report cites was opened by the review session. Two notes for the record: `source = "generic"` implements only the wide half of the label "reads a generic long or wide table", and the report's method list mentions `rg`, which the session does not show. The report records no defects; I looked for none.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| IO-STD-INPUT | ✓ | confirmed | All five cited ranges show the missing-argument stops, the `match.arg` restrictions, the `make.unique` uniqueness fixes with warnings and the protein.info duplicate stop. See 1. |
| IO-STD-OUTPUT | ✓ | confirmed | `@return`/`@details` document the returned and written types, the cited tests assert S4 class, dimensions and column names, and `export.report` appends `.html`. See 2. |
| IO-PRV-SOURCE | ✗ | confirmed | `setClass("DEprot", ...)` has no source/version/file slot and `.build.export.metadata` records none either; only the file *name* is echoed in a message. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| reads DIA-NN output | confirmed | The `switch` dispatches `"diann"`/`"diann.matrix"` to `.read.diann`/`.read.diann.matrix`, which pick DIA-NN columns and stop with a message when they are absent. See 4. |
| reads MaxQuant output | confirmed | `.read.maxquant` requires a `'Majority protein IDs'`-like column and defaults to `"LFQ intensity"`. See 4. |
| reads FragPipe output | confirmed | `.read.fragpipe` parses per-sample `MaxLFQ Intensity`-style suffixes and stops when none is found. See 4. |
| reads Spectronaut output | confirmed | Both `"spectronaut"` (long, `F.PeakArea`/`PG.Quantity`) and `"spectronaut.pivot"` (wide, `PG.Quantity`) dispatch to their own readers. See 4. |
| reads a generic long or wide table | confirmed | `.read.generic` builds a matrix from `id.column` + `sample.columns`, i.e. a generic wide table; there is no generic long-format path, so only one disjunct of the label holds. See 5. |
| writes an analysis-ready container (e.g. SummarizedExperiment, AnnData) | confirmed | `export.external` builds SummarizedExperiment, QFeatures, MSnSet, EList or a plain list; AnnData is only an example in the label and is not required. See 6. |
| reads MSstats/MSstatsTMT output | confirmed | `import.msstats` extracts the `ProteinLevelData` table from a `dataProcess()`/`proteinSummarization()` object (or an `.rds` path) and dispatches on LFQ/TMT; no io row names MSstats. See 7. |
| reads Proteome Discoverer output | confirmed | `"proteome.discoverer"` dispatches to `.read.proteome.discoverer`, documented with the default quantity `"Abundances (Normalized)"`; no io row names it. See 4. |
| writes tabular results to a folder | confirmed | `export.analyses` creates `output.folder` and writes `metadata.tsv`, `raw_counts.tsv`, `normalized_counts.tsv` and the RDS; the container row covers in-memory containers, so this is not a duplicate. See 8. |

# Details

## 1. IO-STD-INPUT: the cited checks exist and sit on the documented path

I opened every range the report cites for this verdict. `load.counts2.R` L55–L100 contains the four `missing(...)` stops for `counts`, `metadata`, `data.type` and `log.base`, the `data.type` value restriction, the "must be either a matrix or a data.frame" stop, and `check.rownames()`, which stops on absent/empty row names and applies `make.unique` with a warning on duplicates (L62–L84). `import.external.R` L140–L155 has the `missing(file)` stop and the three `match.arg` calls for `source`, `summarization` and `install.missing`. `.finalize.import` L433–L436 applies `make.unique` to duplicated sample names with a warning, and L470–L494 stops when metadata lists a sample absent from the data, discards the reverse case with a message, and reorders the columns to `meta.ids` (L496). `internal_functions.protein.info.R` L155–L162 stops on duplicated protein IDs. The diagnostic messages claimed in the text are all present too: all-NA rows removed with a count (`load.counts2.R` L109–L111), linear counts log2-transformed with a message (L122–L123), other bases rescaled with a message (L127–L132), columns reordered with a message (L183). Nothing here rests on the reviewer's own probes, so the ✓ stands.

- [load.counts2() input checks and uniqueness](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/load.counts2.R#L55-L100)
- [import.external() argument checks](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L140-L155)
- [sample-name de-duplication in the import finalizer](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/internal_functions.import.R#L433-L436)
- [metadata/data sample consistency](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/internal_functions.import.R#L470-L496)
- [duplicate protein IDs in protein.info stop](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/internal_functions.protein.info.R#L155-L162)

## 2. IO-STD-OUTPUT: return types documented, classes and shapes tested

`export.external.R` L1–L87 is the roxygen block: it names the five destination classes, states in `@details` that parameters with no equivalent are written to the metadata list, and carries `@return An object of the class indicated by format` (L56). `import.external.R` L77 is `@return A DEprot object (S4 vector).` The cited tests assert what the report says: `test-import.external.R` L21–L35 holds `expect_s4_class(dpo, "DEprot")`, `expect_equal(ncol(cnt), 2)` and the contaminant-removal assertion; `sort(colnames(...))` appears at L106 of the same file and `nrow(cnt)` at L49 and L92, so the claim about dimensions and column names is supported by the file even though it is not all inside L21–L35. `test-export.R` L66–L76 holds `expect_s4_class(se, "SummarizedExperiment")` and `expect_equal(ncol(se), nrow(tb.limma@metadata))`; `ncol(rowData(se))` is asserted at L88. `export.report.R` L762–L765 appends `.html` when `output.file` lacks an HTML extension, and that code lies inside `export.report()` (which starts at L74 and takes `output.file` as its second argument). One point I could not tie to a line: the slots are declared `"ANY"` in `setClass`, with the "Numeric matrix" description living only in the roxygen `@slot` text, so "the numeric count matrices stay numeric" is a documentation-level claim rather than a class constraint; the verdict does not turn on it.

- [export.external() @details and @return](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.external.R#L34-L56)
- [import.external() @return](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L77)
- [export.report() auto .html suffix](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.report.R#L762-L765)
- [tests asserting class and dimensions of imports](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-import.external.R#L21-L35)
- [tests asserting class and dimensions of exported containers](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-export.R#L66-L76)

## 3. IO-PRV-SOURCE: no source-software version and no input file are recorded

`classes.and.methods.R` L27–L45 is the complete `setClass("DEprot", slots = list(...))`: metadata, protein.info, four count slots, log.base, log.transformed, normalized/normalization.method, randomized/randomization.method, imputed/imputation.method and four boxplots — no slot for the source software, its version or the input file. `.build.export.metadata` (`internal_functions.export.R` L241–L254) records `exported.by`, `DEprot.version`, `export.date`, the log base and flags, the method strings, contrasts and analysis parameters, and nothing else; `import.external.R` L390–L406 shows the method strings that name the tool, e.g. `paste0("DIA-NN + MaxLFQ (iq) on '", quant.col, "'")`, and the same pattern appears for Spectronaut (L618), FragPipe (L687), MaxQuant (L748) and Proteome Discoverer (L818). I searched the whole `R/` tree for `version`, `input.file`, `source.file` and `basename(file)`: the only hits are `packageVersion("DEprot")` in the export metadata and the `message("Reading '", basename(file), "' ...")` progress line at `import.external.R` L158, which is printed and not stored. With the version and the file both absent, the ✗ is the right verdict; note that with `clean.sample.names = FALSE` the raw run-file names survive in the column names, which is the closest thing to a recorded input file and still not the criterion.

- [DEprot slots (no source/version/file slot)](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/classes.and.methods.R#L27-L45)
- [source tool name encoded in normalization.method](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L384-L406)
- [export metadata list](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/internal_functions.export.R#L241-L254)

## 4. The five external-tool readers

The `switch(source, ...)` at `import.external.R` L168–L207 is the documented dispatch: `"diann"` → `.read.diann` (L362), `"diann.matrix"` → `.read.diann.matrix` (L442), `"spectronaut"` → `.read.spectronaut` (L504), `"spectronaut.pivot"` → `.read.spectronaut.pivot` (L586), `"fragpipe"` → `.read.fragpipe` (L636), `"maxquant"` → `.read.maxquant` (L706), `"proteome.discoverer"` → `.read.proteome.discoverer` (L767), `"generic"` → `.read.generic` (L834). The cited evidence ranges (L169–L179, L181–L191, L193–L195, L197–L200, L202–L205) each contain exactly the dispatch arm the report names. Each reader is tool-specific rather than a stub: `.read.fragpipe` picks per-sample suffixes such as `"MaxLFQ Intensity"`, `"MaxLFQ Unique Intensity"` and stops with the available suffixes listed when none matches; `.read.maxquant` requires a `'Majority protein IDs'`-like column and drops `Reverse`/contaminant/`Only identified by site` rows. The documentation links land on the roxygen block: L3–L7 names the tools, and the default-quantity table at L61–L71 has one row per source (`maxquant` at L69, `fragpipe` at L68, `spectronaut`/`spectronaut.pivot` at L66–L67, `proteome.discoverer` at L70), so the documentation links describe the features as labelled.

- [dispatch on source](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L167-L207)
- [.read.fragpipe](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L636-L690)
- [.read.maxquant](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L706-L748)
- [documented default quantity per source](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L61-L71)

## 5. "reads a generic long or wide table": wide only

`.read.generic` (L834–L859) requires both `id.column` and `sample.columns`, stops when either is missing or when a named column is absent from the file, and reshapes the file with `.wide.to.matrix`, returning `quantity = "user-defined"`. The documentation link L42–L44 documents exactly those two `source = "generic"` arguments, so the evidence is on target. What I could not find is any generic *long* path: `import.external()` has no argument naming a run column or a value column for the generic source, and a search of `R/` for long-format handling turns up only the tool-specific readers. `load.counts2()` takes a matrix, i.e. already wide. Since the label is a disjunction and the wide half is implemented and documented, I confirm the feature, but the row's "long" half has no implementation behind it.

- [.read.generic](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L834-L859)
- [generic-source arguments documented](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L42-L44)

## 6. "writes an analysis-ready container"

`export.external()` (L89–L185) checks the object class, restricts `format` with `match.arg` to `summarizedexperiment|qfeatures|msnset|elist|list`, collects the assays, builds the row and column annotations and the metadata list, and dispatches to `.build.summarized.experiment`, `.build.qfeatures`, `.build.msnset`, `.build.elist` or a plain list — so the cited range L89–L185 does show the container construction. The three aliases named in the report's implementation string exist and are exported: `as.SummarizedExperiment` (L210), `as.QFeatures` (L238) and `as.MSnSet` (L266), all listed in `NAMESPACE`. `AnnData`, named in the label, is nowhere in the package; it appears in the label only as an "e.g.", and SummarizedExperiment is implemented, so the label holds.

- [export.external() body and format dispatch](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.external.R#L89-L185)
- [container aliases](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.external.R#L190-L266)

## 7. New feature: reads MSstats/MSstatsTMT output

`import.msstats()` (L90–L143) accepts the object from `MSstats::dataProcess()` or `MSstatsTMT::proteinSummarization()`, the `ProteinLevelData`/`RunlevelData` data.frame alone, or a path to an `.rds`; it stops when `object` is missing, restricts `type` to `auto|lfq|tmt`, extracts the protein table with `.extract.msstats.table`, auto-detects TMT from the presence of `Channel` and `Mixture`, and dispatches to `.read.msstats.tmt` or `.read.msstats.lfq`. The documentation link L1–L88 is the roxygen block for the same function, including the TMT caveats, so it describes the feature as labelled. The label is neutral and no io row names MSstats or MSstatsTMT, and the reader is not the generic row (it takes an R object, not a table), so this is not a duplicate.

- [import.msstats()](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.msstats.R#L90-L143)
- [import.msstats() documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.msstats.R#L1-L88)

## 8. New feature: writes tabular results to a folder

`export.analyses()` requires a `DEprot.analyses` object, validates `contrast.subset` against the analyses list, creates `output.folder` (removing any previous one) and a `differential_analyses` sub-folder, saves the object as `differential_analyses.Rds`, and writes `metadata.tsv`, `counts/raw_counts.tsv` and `counts/normalized_counts.tsv` with `write.table`, plus boxplot PDFs. One small anchor note: the report's evidence range L39–L76 covers the signature and the folder creation but stops just before the first `write.table` (L92); the tables themselves are at L92–L115, a few lines past the cited range, so the claim is true but the anchor is short. The existing io row is about in-memory analysis containers (SummarizedExperiment and friends), not about writing a table folder, so the label is not a duplicate and it is phrased neutrally.

- [export.analyses() signature and folder handling](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.analyses.R#L39-L76)
- [tabular output written into the folder](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.analyses.R#L84-L115)

# Not run

- Nothing of DEprot was installed or executed: no test, script, example or build was run, in my session or (per the session log) in the review session. All checks are source inspection at the pinned commit.
- The intensity scale (linear vs log2) of the external tools' quantity columns was not checked; it is a property of DIA-NN, Spectronaut and the others, not of this repository.
- "reads AlphaDIA output" is recorded as `"not found"` in the report and was therefore not checked, per the skill; I did not verify the absence myself.
- Whether the tests pass was not checked; only that the cited assertions exist.