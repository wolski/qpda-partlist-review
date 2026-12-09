---
title: "deprot — IO: adversary review"
author: "qpda adversary review (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: deprot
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
      outcome: "confirmed"
      reason: "The entry points do assert types, lengths and ID uniqueness with diagnostics, and the cited lines show it. See 1."
    - criterion: IO-STD-OUTPUT
      outcome: "confirmed"
      reason: "Return types and the DEprot slot structure are documented and the cited tests assert classes, dimensions and slot contents. See 2."
    - criterion: IO-PRV-SOURCE
      outcome: "confirmed"
      reason: "The DEprot class has no slot for the input file path or the software version, and no import path stores them. See 3."
  feature_checks:
    - label: reads DIA-NN output
      outcome: "confirmed"
      reason: ".read.diann and .read.diann.matrix exist at the cited lines and the vignette documents them. See 4."
    - label: reads MaxQuant output
      outcome: "confirmed"
      reason: ".read.maxquant reads proteinGroups.txt at the cited lines and is documented. See 5."
    - label: reads FragPipe output
      outcome: "confirmed"
      reason: ".read.fragpipe reads combined_protein/peptide at the cited lines and is documented. See 6."
    - label: reads Spectronaut output
      outcome: "confirmed"
      reason: ".read.spectronaut and .read.spectronaut.pivot exist at the cited lines and are documented. See 7."
    - label: writes an analysis-ready container (e.g. SummarizedExperiment, AnnData)
      outcome: "confirmed"
      reason: "export.external builds SummarizedExperiment/QFeatures/MSnSet/EList/list with the as.* shortcuts at the cited lines. See 8."
    - label: reads Proteome Discoverer output
      outcome: "confirmed"
      reason: ".read.proteome.discoverer exists at the cited lines and is documented; no existing IO row covers it. See 9."
    - label: reads MSstats / MSstatsTMT summarized objects
      outcome: "confirmed"
      reason: "import.msstats exists at the cited lines and is documented; no existing IO row covers it. See 10."
    - label: precursor-to-protein summarization on import (MaxLFQ via iq, sum, median)
      outcome: "confirmed"
      reason: ".maxlfq.rollup and the summarization switch exist at the cited lines; no existing IO row covers it. See 11."
    - label: writes analysis results to a folder of files
      outcome: "confirmed"
      reason: "export.analyses exists at the cited lines and is documented; no existing IO row covers it. See 12."
    - label: writes an HTML QC and analysis report
      outcome: "confirmed"
      reason: "export.report builds an HTML report at the cited lines and is documented; no existing IO row covers it. See 13."
  not_run:
    - "The tool was not installed, loaded or executed; no test was run, so the assertions were not observed passing."
    - "The 'reads AlphaDIA output' (not found) and 'reads a generic long or wide table' (unclear) feature entries were not checked, per the skill's scope."
    - "The optional MaxLFQ (iq) and parquet (nanoparquet/arrow) code paths were only read in source, not exercised."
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

- Components cloned: DEprot at aadef39325590ac0bb627adf658de331054ec857 (`git init -q src/DEprot && git -C src/DEprot fetch -q --depth 1 <repo> <sha> && git -C src/DEprot checkout -q --detach FETCH_HEAD`; `rev-parse HEAD` → aadef39325590ac0bb627adf658de331054ec857).
- Session read: the reviewer cloned the repo, then inspected the source and tests with read-only `ls`, `find`, `wc`, `grep`/`rg -n`, `nl -ba`, `sed -n`, `head` and `cat`. It opened in full `R/import.external.R`, `R/internal_functions.import.R`, `R/load.counts2.R`, and ran targeted `nl`/`sed` ranges over `R/classes.and.methods.R`, `R/import.msstats.R`, `R/export.external.R`, `R/internal_functions.protein.info.R`, `R/export.analyses.R`, `R/export.report.R`, `R/generate.mm.R` and the test files (`test-load.counts2.R`, `test-import.external.R`, `test-import.readers.R`, `test-import.internals.R`, `test-import.msstats.R`, `test-export.R`). It never installed, loaded or executed the tool; the two no-match `grep` calls (AlphaDIA, exported `read.*` shortcuts) each returned exit 1, matching the report.
- Prompt check: passed, quoted from input/prompt_check.txt — "passed: the session's first user message equals the rendered prompt".

# Headline

All three verdicts (IO-STD-INPUT ✓, IO-STD-OUTPUT ✓, IO-PRV-SOURCE ✗) are confirmed against the code at the pinned commit; the reviewer opened every file it cites and the cited line ranges match the claimed code. All four "found" features and all five proposed new features are real: each implementation exists at the pinned commit, the cited evidence lines show it, and the vignette documents it. No false feature claims were found, and the two "not found"/"unclear" entries fall outside the checked scope. The report's two self-noticed defects (vignette-only `read.*` shortcuts, and a mislabelled "not numeric" test) were independently re-verified and hold, though the precise error source in the second is a minor nuance.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| IO-STD-INPUT | ✓ | confirmed | Entry points assert types/lengths/ID-uniqueness with diagnostics; cited lines show it. See 1. |
| IO-STD-OUTPUT | ✓ | confirmed | Return types and slot structure are documented and tested; cited lines and tests show it. See 2. |
| IO-PRV-SOURCE | ✗ | confirmed | No slot or code path records the input file or the software version with the data. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| reads DIA-NN output | confirmed | `.read.diann`/`.read.diann.matrix` and docs present. See 4. |
| reads MaxQuant output | confirmed | `.read.maxquant` and docs present. See 5. |
| reads FragPipe output | confirmed | `.read.fragpipe` and docs present. See 6. |
| reads Spectronaut output | confirmed | `.read.spectronaut`/`.read.spectronaut.pivot` and docs present. See 7. |
| writes an analysis-ready container (e.g. SummarizedExperiment, AnnData) | confirmed | `export.external` + `as.*` shortcuts and docs present. See 8. |
| reads Proteome Discoverer output | confirmed | `.read.proteome.discoverer` and docs present; not an existing IO row. See 9. |
| reads MSstats / MSstatsTMT summarized objects | confirmed | `import.msstats` and docs present; not an existing IO row. See 10. |
| precursor-to-protein summarization on import (MaxLFQ via iq, sum, median) | confirmed | `summarization` switch + `.maxlfq.rollup` present; not an existing IO row. See 11. |
| writes analysis results to a folder of files | confirmed | `export.analyses` and docs present; not an existing IO row. See 12. |
| writes an HTML QC and analysis report | confirmed | `export.report` and docs present; not an existing IO row. See 13. |

# Details

## 1. IO-STD-INPUT: input checks, diagnostics and identifier uniqueness

The report claims the entry points assert types, lengths and ID uniqueness with diagnostic messages, and that uniqueness is enforced (`make.unique` or `stop`) and tested. The code at the pinned commit bears this out.

- `import.external()` validates `source`, `summarization` and `install.missing` with `match.arg` ([R/import.external.R L145-L154](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L145-L154)), and `missing(file)` stops with a message (L141-L143).
- `.read.table.any` checks `file.exists` and dispatches on extension ([R/internal_functions.import.R L102-L125](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/internal_functions.import.R#L102-L125)).
- `.pick.column` validates user column names and lists the available columns on failure ([R/internal_functions.import.R L167-L186](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/internal_functions.import.R#L167-L186)).
- Duplicated sample names warn and `make.unique` ([R/internal_functions.import.R L433-L435](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/internal_functions.import.R#L433-L435)); duplicated protein IDs in wide reports are made unique in `.wide.to.matrix` ([R/internal_functions.import.R L290](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/internal_functions.import.R#L290)); duplicated annotation IDs stop listing them ([R/internal_functions.protein.info.R L155-L162](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/internal_functions.protein.info.R#L155-L162)).
- `load.counts2()` checks missing arguments, the counts/metadata types, row-name presence and that the counts columns match the metadata `column.id`, printing both ID sets on mismatch ([R/load.counts2.R L56-L98](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/load.counts2.R#L56-L98), [L160-L169](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/load.counts2.R#L160-L169)).
- Metadata/counts reconciliation stops and names mismatching samples ([R/internal_functions.import.R L470-L494](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/internal_functions.import.R#L470-L494)).
- The uniqueness and conversion behaviours are tested in [test-import.internals.R L171-L187](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-import.internals.R#L171-L187), [test-load.counts2.R L136-L149](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-load.counts2.R#L136-L149), [test-import.external.R L188-L218](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-import.external.R#L188-L218) and [test-import.internals.R L96-L124](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-import.internals.R#L96-L124).

The reviewer's own defect note on [test-load.counts2.R L2-L10](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-load.counts2.R#L2-L10) is real: the test labelled "errors are returned if the table is not numeric" sets `cnt[8,1:10] = "A"` but then never uses `cnt`, and instead passes `iris` as `counts`. My own reading of the control flow suggests the error is actually raised by a non-numeric arithmetic path (`abs()` on the coerced character matrix at `load.counts2` L107) rather than by the row-name/metadata checks the report names — a minor imprecision in the report's defect wording, not in the verdict. Either way the verdict stands: the design does assert types, lengths and uniqueness.

## 2. IO-STD-OUTPUT: documented and tested output types and structure

The report claims return types and object structure are documented and the tests assert classes, dimensions and slot contents. Confirmed.

- `@return` is documented for `load.counts2` ([R/load.counts2.R L16](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/load.counts2.R#L16)), `import.external` ([R/import.external.R L77](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L77)), `import.msstats` ([R/import.msstats.R L62](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.msstats.R#L62)) and `export.external` ([R/export.external.R L56](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.external.R#L56)).
- The `DEprot` class slots are documented and defined ([R/classes.and.methods.R L4-L45](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/classes.and.methods.R#L4-L45)), and `export.external` documents assay naming, ordering and re-indexing rules ([R/export.external.R L34-L54](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.external.R#L34-L54)).
- The tests assert classes/dimensions/slots: [test-import.external.R L21-L107](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-import.external.R#L21-L107), [test-import.readers.R L8-L51](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-import.readers.R#L8-L51), [test-import.msstats.R L7-L16](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-import.msstats.R#L7-L16), [test-load.counts2.R L86-L133](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-load.counts2.R#L86-L133), [test-export.R L66-L156](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-export.R#L66-L156) and [test-export.R L6-L33](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-export.R#L6-L33).
- G4.0 does not bite: `export.analyses` writes `.tsv`/`.pdf`/`.Rds` and `export.report` appends `.html` when missing ([R/export.report.R L21](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.report.R#L21)).

## 3. IO-PRV-SOURCE: source software, version and input files are not recorded

The report's ✗ is correct. The `DEprot` class has no slot for the input file path or the software version ([R/classes.and.methods.R L27-L45](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/classes.and.methods.R#L27-L45)); `import.external` never stores the `file` argument, and `.finalize.import` does not receive it ([R/internal_functions.import.R L399-L407](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/internal_functions.import.R#L399-L407)). I searched the import path and class for `version`/`input.file`/`source.version` and found none.

What is recorded is the tool and quantity, in `normalization.method`: e.g. `"DIA-NN 'PG.MaxLFQ'"` ([R/import.external.R L405](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L405)) and `"MaxQuant 'LFQ intensity'"` ([R/import.external.R L748](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L748)). A software version only appears as the free-text `quantification.software` argument of `generate.mm()` for the Materials-and-Methods paragraph ([R/generate.mm.R L19-L20](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/generate.mm.R#L19-L20)), not attached to the imported data. `export.report` does record `sessionInfo()`/package versions, but in the generated HTML report, not in the imported object. So the criterion is not met.

## 4. reads DIA-NN output

`import.external` dispatches `source="diann"` to `.read.diann` ([R/import.external.R L170-L175](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L170-L175)) and `source="diann.matrix"` to `.read.diann.matrix` ([R/import.external.R L177-L179](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L177-L179)). `.read.diann` is at L362-L427 and `.read.diann.matrix` at L442-L483, exactly the cited range. The roxygen docs mention DIA-NN ([R/import.external.R L3-L18](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L3-L18)) and the vignette table lists `diann`/`diann.matrix` ([vignette L2840-L2841](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2840-L2841)). Confirmed.

## 5. reads MaxQuant output

`source="maxquant"` dispatches to `.read.maxquant` ([R/import.external.R L197-L200](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L197-L200)), which reads `proteinGroups.txt` and its documented column/prefix handling at [R/import.external.R L706-L751](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L706-L751). The vignette lists `maxquant` → `proteinGroups.txt` ([vignette L2845](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2845)). Confirmed.

## 6. reads FragPipe output

`source="fragpipe"` dispatches to `.read.fragpipe` ([R/import.external.R L193-L195](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L193-L195)), reading `combined_protein.tsv`/`combined_peptide.tsv` at [R/import.external.R L636-L690](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L636-L690). The vignette lists `fragpipe` → the combined files ([vignette L2844](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2844)). Confirmed.

## 7. reads Spectronaut output

`source="spectronaut"` dispatches to `.read.spectronaut` ([R/import.external.R L181-L186](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L181-L186)) at [R/import.external.R L504-L570](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L504-L570); `source="spectronaut.pivot"` dispatches to `.read.spectronaut.pivot` ([R/import.external.R L188-L191](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L188-L191)) at [R/import.external.R L586-L621](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L586-L621). The vignette lists both at [vignette L2842-L2843](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2842-L2843). Confirmed.

## 8. writes an analysis-ready container (e.g. SummarizedExperiment, AnnData)

`export.external` is at [R/export.external.R L89-L185](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.external.R#L89-L185) and builds `SummarizedExperiment`, `QFeatures`, `MSnSet`, `EList` or a plain `list` via the `format` switch, with the `as.SummarizedExperiment`/`as.QFeatures`/`as.MSnSet` shortcuts at [R/export.external.R L210-L269](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.external.R#L210-L269); all three shortcuts are exported in `NAMESPACE`. The vignette documents the formats at [vignette L2947-L2985](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2947-L2985). AnnData is only an illustrative example in the label ("e.g."); the implementation does not claim it, so there is no false claim. Confirmed.

## 9. reads Proteome Discoverer output (new feature)

`.read.proteome.discoverer` is at [R/import.external.R L767-L821](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L767-L821) and dispatched from `source="proteome.discoverer"` ([R/import.external.R L202-L205](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L202-L205)). The vignette lists it ([vignette L2846](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2846)). No existing IO row covers it. Label is neutral and descriptive. Confirmed.

## 10. reads MSstats / MSstatsTMT summarized objects (new feature)

`import.msstats` is at [R/import.msstats.R L90-L120](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.msstats.R#L90-L120), and is exported. The vignette documents it at [vignette L2894-L2930](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2894-L2930). No existing IO row covers it. Confirmed.

## 11. precursor-to-protein summarization on import (MaxLFQ via iq, sum, median) (new feature)

`import.external` accepts `summarization` with `match.arg` choices `maxlfq`/`sum`/`median`/`none` ([R/import.external.R L150-L151](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L150-L151)) and `.maxlfq.rollup` implements the `iq` MaxLFQ roll-up at [R/internal_functions.import.R L317-L373](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/internal_functions.import.R#L317-L373). The vignette documents the `summarization` behaviour at [vignette L2851](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2851). No existing IO row covers it (the `summarisation` part is a separate part, and its MaxLFQ/sum rows are not IO rows). Label is neutral. Confirmed.

## 12. writes analysis results to a folder of files (new feature)

`export.analyses` is at [R/export.analyses.R L39-L120](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.analyses.R#L39-L120), writes a folder of `.tsv`/`.pdf`/`.Rds` files, and is exported. The vignette documents it at [vignette L2083-L2090](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2083-L2090). No existing IO row covers it. Confirmed.

## 13. writes an HTML QC and analysis report (new feature)

`export.report` is documented at [R/export.report.R L1-L74](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.report.R#L1-L74) and renders a self-contained HTML report via `rmarkdown`. The vignette documents it at [vignette L2091-L2096](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2091-L2096). No existing IO row covers it. Confirmed.

# Not run

- The tool was not installed, loaded or executed; no test was run, so the assertions were not observed passing.
- The 'reads AlphaDIA output' (not found) and 'reads a generic long or wide table' (unclear) feature entries were not checked, per the skill's scope.
- The optional MaxLFQ (`iq`) and parquet (`nanoparquet`/`arrow`) code paths were only read in source, not exercised.
