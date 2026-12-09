---
title: "deprot — IO: AI-assisted part review"
author: "Codex (AI-assisted, Codex / GPT-6)"
date: 2026-12-08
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
  harness: Codex
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: IO-STD-INPUT
      verdict: "✗"
      reason: "File and column checks give diagnostics, but scalar arguments are truncated, numeric coercion can be silent, and metadata identifier uniqueness is unchecked. See 1."
    - criterion: IO-STD-OUTPUT
      verdict: "✗"
      reason: "The manuals describe the major result types and tests assert several shapes, but disk export tests do not check written table schemas and container coverage is incomplete. See 2."
    - criterion: IO-PRV-SOURCE
      verdict: "✗"
      reason: "Some imports preserve a software name in the normalization label, while source software versions and input paths are not recorded with the imported data. See 3."
  features:
    - label: "reads DIA-NN output"
      status: "found"
      implementation: "import.external(source = 'diann' or 'diann.matrix')"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L362-L482"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/import.external.Rd#L110-L124"
    - label: "reads MaxQuant output"
      status: "found"
      implementation: "import.external(source = 'maxquant')"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L706-L750"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/import.external.Rd#L110-L120"
    - label: "reads FragPipe output"
      status: "found"
      implementation: "import.external(source = 'fragpipe')"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L636-L689"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/import.external.Rd#L139-L143"
    - label: "reads Spectronaut output"
      status: "found"
      implementation: "import.external(source = 'spectronaut' or 'spectronaut.pivot')"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L504-L620"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/import.external.Rd#L110-L120"
    - label: "reads AlphaDIA output"
      status: "not found"
    - label: "reads a generic long or wide table"
      status: "found"
      implementation: "import.external(source = 'generic', id.column, sample.columns) · wide tables"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L834-L859"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/import.external.Rd#L145-L150"
    - label: "writes an analysis-ready container (e.g. SummarizedExperiment, AnnData)"
      status: "found"
      implementation: "export.external(); as.SummarizedExperiment(); as.QFeatures(); as.MSnSet()"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.external.R#L137-L269"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/export.external.Rd#L56-L85"
  new_features:
    - label: "reads Proteome Discoverer output"
      implementation: "import.external(source = 'proteome.discoverer')"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L767-L821"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/import.external.Rd#L110-L120"
    - label: "reads summarized MSstats and MSstatsTMT output"
      implementation: "import.msstats()"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.msstats.R#L114-L164"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/import.msstats.Rd#L23-L33"
    - label: "writes a directory of differential analysis results and supporting files"
      implementation: "export.analyses()"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.analyses.R#L76-L128"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2083-L2087"
    - label: "writes an HTML quality-control and differential analysis report"
      implementation: "export.report()"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.report.R#L762-L802"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/export.report.Rd#L72-L82"
  defects:
    - summary: "The overview vignette advertises five public read.* shortcuts, but the pinned package exposes import.external() and implements the source-specific readers as internal helpers."
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2884-L2891"
  not_run:
    - "DEprot, its optional dependencies, examples, test suite and report rendering were not installed or run under the source-only review. Runtime compatibility with actual vendor reports and the generated output files were not checked."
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

qpda-review, from local plugin.

# Method

- Components cloned: DEprot at `aadef39325590ac0bb627adf658de331054ec857`.
- Commands run, verbatim, with their exit status

  - `cat .agents/skills/qpda-review/SKILL.md; ls -a` → 0
  - `git init -q src/DEprot` → 0
  - `cat .agents/skills/qpda-review/references/report-template.md` → 0
  - `rg -A 58 'id: io' .agents/skills/qpda-review/references/partlist.yaml` → 0
  - `ls .agents/skills/qpda-review/references/standards` → 0
  - `rg -A 5 'EA2\.1\b|EA4\.0\b|EA6\.0\b' .agents/skills/qpda-review/references/standards/eda.md` → 0
  - `head -25 harness.log` → 0
  - `rg -A 4 'G2\.[019]\b|G4\.0\b' .agents/skills/qpda-review/references/standards/general.md` → 0
  - `git -C src/DEprot fetch -q --depth 1 https://github.com/sebastian-gregoricchio/DEprot aadef39325590ac0bb627adf658de331054ec857` → 0
  - `git -C src/DEprot checkout -q --detach FETCH_HEAD` → 0
  - `git -C src/DEprot rev-parse HEAD` → 0
  - `rg --files --hidden -g '!.git' src/DEprot` → 0
  - `nl -ba src/DEprot/README.md` → 0
  - `rg --files src/DEprot/R -g '*import*' -g '*export*' -g '*load.counts*'` → 0
  - `rg -in 'alphadia|alphapept' src/DEprot/R src/DEprot/man src/DEprot/vignettes src/DEprot/tests src/DEprot/NEWS.md` → 1
  - `nl -ba src/DEprot/man/import.external.Rd` → 0
  - `nl -ba src/DEprot/man/export.external.Rd` → 0
  - `nl -ba src/DEprot/man/import.msstats.Rd` → 0
  - `nl -ba src/DEprot/R/import.external.R` → 0
  - `rg -n '^\.[a-z]|stop\(|warning\(|duplicate|as.numeric|file|source' src/DEprot/R/internal_functions.import.R` → 0
  - `rg -n 'stop\(|warning\(|duplic|length\(|is\.|new\(|read\(' src/DEprot/R/load.counts2.R src/DEprot/R/load.counts.R` → 0
  - `rg -n 'source|file|version|finalize|stop\(' src/DEprot/R/import.msstats.R` → 0
  - `rg -n 'export\((import|load.counts|export|as\.)' src/DEprot/NAMESPACE` → 0
  - `rg -n 'test_that|expect_' src/DEprot/tests/testthat/test-export.R src/DEprot/tests/testthat/test-import.external.R src/DEprot/tests/testthat/test-import.msstats.R` → 0
  - `rg -n 'write|function\(|return\(|filename|file.name|paste0|ggsave' src/DEprot/R/export.analyses.R src/DEprot/R/export.report.R src/DEprot/R/export.external.R src/DEprot/R/internal_functions.export.R` → 0
  - `rg -n 'load.counts2|import.external|import.msstats|export.report|export.analyses|export.external' src/DEprot/vignettes src/DEprot/NEWS.md` → 0
  - `rg -n 'aggregate|make.unique|metadata =|normalization.method|return\(' src/DEprot/R/internal_functions.import.R src/DEprot/R/load.counts2.R` → 0
  - `rg -n 'read\.(diann|spectronaut|fragpipe|maxquant)\s*(=|<-)|export\(read\.' src/DEprot/R src/DEprot/NAMESPACE` → 0
  - `rg -n '^\.read|return\(list|normalization.method' src/DEprot/R/import.external.R src/DEprot/R/import.msstats.R` → 0
  - `rg -n 'as\.|switch|build\.|return\(' src/DEprot/R/export.external.R` → 0
  - `nl -ba src/DEprot/man/export.analyses.Rd` → 0
  - `rg -n 'output.file|value|description|section' src/DEprot/man/export.report.Rd` → 0
  - `rg -n 'expect_|test_that' src/DEprot/tests/testthat/test-load.counts2.R` → 0
  - `rg -n 'export.external\(|keep.object|import.*(version|file)' src/DEprot/tests` → 0
  - `rg -n 'policy|interactive|always|install.packages' src/DEprot/R/internal_functions.import.R` → 0
  - `rg -n 'read\.diann\(|read\.diann\.matrix\(|read\.spectronaut\(|read\.fragpipe\(|read\.maxquant\(' src/DEprot/R src/DEprot/NAMESPACE src/DEprot/vignettes` → 0
  - `rg -n -A 65 '^    ###.*data type|^    normalization.method =|^    meta.ids =|^    if \(is.character\(metadata\)' src/DEprot/R/internal_functions.import.R` → 0
  - `rg -n -A 25 'readRDS|new\(Class' src/DEprot/R/import.msstats.R src/DEprot/R/load.counts2.R` → 0
  - `rg -n -A 12 '^    if \(is.na\(id.col\)|^    if \(length\(quant.cols\)' src/DEprot/R/import.external.R` → 0
  - `git -C src/DEprot status --porcelain` → 0
  - `rg -n -A 11 '### never install|answer =|installer\(' src/DEprot/R/internal_functions.import.R` → 0
  - `rg -n -A 14 'output.file <- paste0|invisible\(' src/DEprot/R/export.report.R` → 0
  - `rg -n -A 28 '^\.build.summarized.experiment =' src/DEprot/R/internal_functions.export.R` → 0
  - `rg -n -A 16 'value\{|description\{' src/DEprot/man/load.counts2.Rd` → 0
  - `rg -n 'version|harness|model' .agents -g '!*.md' -g '!*.yaml'` → 1
  - `rg -n -A 34 '^\.wide.to.matrix =' src/DEprot/R/internal_functions.import.R` → 0
  - `rg -n -A 20 '^    meta.ids|^    if \(isTRUE\(verbose\) &&' src/DEprot/R/load.counts2.R` → 1
  - `rg -n -A 10 'export.external =|^as\.' src/DEprot/R/export.external.R` → 0
  - `rg -n -A 10 '^\\value' src/DEprot/man/export.report.Rd` → 0
  - `rg -n -A 9 'A final section|written|## Export' src/DEprot/vignettes/articles/DEprot.overview.vignette.Rmd -m 4` → 0

  - `rg -n -A 7 '^    return\(list\(counts|^    imported =|^if \(!grepl.*html' src/DEprot/R/import.external.R src/DEprot/R/export.report.R` → 0
  - `ruby -ryaml -rdate -e 'report = File.read("report.md"); y = YAML.safe_load(report.split(/^---\s*$\n/)[1], permitted_classes: [Date]); part = YAML.load_file(".agents/skills/qpda-review/references/partlist.yaml")["parts"].find { |p| p["id"] == "io" }; q = y.fetch("qpda"); abort unless q["features"].map { |f| f["label"] } == part["features"].map { |f| f["label"] }; abort unless q["verdicts"].map { |v| v["criterion"] } == part["criteria"].map { |v| v["id"] }; abort unless q["verdicts"].all? { |v| ["✓", "✗", "not claimed"].include?(v["verdict"]) }; abort unless q["features"].select { |f| f["status"] == "found" }.all? { |f| %w[implementation evidence documentation].all? { |k| f[k] } }; abort unless (q["new_features"].map { |f| f["label"] } & q["features"].map { |f| f["label"] }).empty?; component = q["components"].first; prefix = "#{component.fetch("repository")}/blob/#{component.fetch("commit")}/"; report.scan(%r{https://[^\s\)\"]+/blob/[^\s\)\"]+}).each { |url| abort url unless url.start_with?(prefix); path, a, b = url.delete_prefix(prefix).match(/\A(.+)#L(\d+)-L(\d+)\z/).captures; abort url unless a.to_i <= b.to_i && File.foreach("src/DEprot/#{path}").count >= b.to_i }; q["verdicts"].each_with_index { |v,i| section = report.split(/^## /).find { |s| s.start_with?("#{i+1}. #{v["criterion"]}:") }; abort unless section&.include?(prefix) }; puts "Report checks passed"'` → 0

- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

DEprot imports vendor reports, generic wide tables and summarized MSstats/MSstatsTMT results into an S4 `DEprot` object. It returns analysis-ready R containers and writes results folders and HTML reports. The three criteria have gaps in input validation, output structure tests and source provenance.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| IO-STD-INPUT | ✗ | File and column checks give diagnostics, but scalar arguments are truncated, numeric coercion can be silent, and metadata identifier uniqueness is unchecked. See 1. |
| IO-STD-OUTPUT | ✗ | The manuals describe the major result types and tests assert several shapes, but disk export tests do not check written table schemas and container coverage is incomplete. See 2. |
| IO-PRV-SOURCE | ✗ | Some imports preserve a software name in the normalization label, while source software versions and input paths are not recorded with the imported data. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| reads DIA-NN output | found | [import.external(source = 'diann' or 'diann.matrix')](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L362-L482), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/import.external.Rd#L110-L124) |
| reads MaxQuant output | found | [import.external(source = 'maxquant')](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L706-L750), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/import.external.Rd#L110-L120) |
| reads FragPipe output | found | [import.external(source = 'fragpipe')](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L636-L689), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/import.external.Rd#L139-L143) |
| reads Spectronaut output | found | [import.external(source = 'spectronaut' or 'spectronaut.pivot')](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L504-L620), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/import.external.Rd#L110-L120) |
| reads AlphaDIA output | not found | |
| reads a generic long or wide table | found | [import.external(source = 'generic', id.column, sample.columns) · wide tables](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L834-L859), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/import.external.Rd#L145-L150) |
| writes an analysis-ready container (e.g. SummarizedExperiment, AnnData) | found | [export.external(); as.SummarizedExperiment(); as.QFeatures(); as.MSnSet()](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.external.R#L137-L269), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/export.external.Rd#L56-L85) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| reads Proteome Discoverer output | [import.external(source = 'proteome.discoverer')](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L767-L821), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/import.external.Rd#L110-L120) |
| reads summarized MSstats and MSstatsTMT output | [import.msstats()](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.msstats.R#L114-L164), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/import.msstats.Rd#L23-L33) |
| writes a directory of differential analysis results and supporting files | [export.analyses()](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.analyses.R#L76-L128), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2083-L2087) |
| writes an HTML quality-control and differential analysis report | [export.report()](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.report.R#L762-L802), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/export.report.Rd#L72-L82) |

# Details

## 1. IO-STD-INPUT: Length, type and identifier checks

Import checks required arguments and reports missing files or columns. The finalizer diagnoses mismatched sample names and warns before making duplicate count-column names unique. Direct loading also checks count-table classes and invalid protein row names. For G2.0 and G2.1, the external importer coerces several arguments to character and uses their first element before checking allowed values. For G2.9, the wide reader suppresses warnings during numeric conversion and silently makes protein IDs unique. For EA2.1, the finalizer compares the sets of metadata IDs and count-column names, then indexes by the original metadata ID vector without checking its uniqueness.

- [External import argument checks and file dispatch](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L140-L164)
- [File and reader checks](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/internal_functions.import.R#L102-L124)
- [Wide-table conversion and protein identifier repair](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/internal_functions.import.R#L265-L293)
- [Sample identifier repair and metadata matching](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/internal_functions.import.R#L421-L496)
- [Direct count loader validation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/load.counts2.R#L56-L104)
- [Tests for metadata mismatches and malformed imports](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-import.external.R#L188-L268)

## 2. IO-STD-OUTPUT: Documented and tested result structure

The import manuals specify an S4 `DEprot` return value. Import tests check classes, dimensions and sample labels. The container exporter documents the target classes and how counts and annotations map to their structure. It passes the assay matrices and annotations directly to the SummarizedExperiment constructor, consistent with the intended types under EA4.0. The tests cover the class of four container formats and some SummarizedExperiment dimensions and annotations. They leave the plain-list return and much of the output schema untested under EA6.0, including column types.

The analysis-folder exporter gives its files fixed extensions and the HTML exporter adds `.html` when needed, addressing G4.0. Folder tests check paths, file presence and contrast selection. They do not read back the TSV files to assert column names, types or dimensions. HTML tests check file creation and size.

- [Import return class and data reshaping](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/import.external.Rd#L88-L96)
- [Import tests for output class, size and names](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-import.external.R#L83-L106)
- [Container output documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/export.external.Rd#L56-L85)
- [Container dispatch and plain-list structure](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.external.R#L137-L184)
- [SummarizedExperiment constructor](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/internal_functions.export.R#L281-L298)
- [Container output assertions](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-export.R#L66-L156)
- [Analysis-folder file names and table construction](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.analyses.R#L76-L128)
- [Analysis-folder export assertions](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-export.R#L6-L46)
- [HTML filename and return value](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.report.R#L762-L802)
- [HTML output assertions](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-export.R#L173-L209)

## 3. IO-PRV-SOURCE: Source software, version and files

Readers can supply a software-bearing normalization label, such as DIA-NN MaxLFQ/QuantUMS or MSstats dataProcess summarization. The common finalizer passes the label to `load.counts2()` for normalized imports. The report file path is used to read the input and is absent from the finalizer arguments. The MSstats reader likewise replaces an RDS path with its contents. The constructor saves counts, sample metadata and processing parameters. It has no fields that record the source software, its version and input paths together.

- [External file reading and source selection](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L157-L164)
- [Finalization call from the external importer](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L209-L219)
- [DIA-NN normalization label](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L477-L482)
- [MSstats RDS loading and reader dispatch](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.msstats.R#L114-L143)
- [MSstats label in the LFQ reader output](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.msstats.R#L336-L340)
- [Finalizer metadata and object construction](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/internal_functions.import.R#L505-L538)
- [DEprot object slots populated on loading](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/load.counts2.R#L332-L353)

# Defects noticed

- The overview vignette advertises five public read.* shortcuts, but the pinned package exposes import.external() and implements the source-specific readers as internal helpers. [Documented shortcuts](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2884-L2891) [Import exports](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/NAMESPACE#L52-L56) [Internal reader dispatch](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L167-L207)

# Not run

- DEprot, its optional dependencies, examples, test suite and report rendering were not installed or run under the source-only review. Runtime compatibility with actual vendor reports and the generated output files were not checked.
- The local skill's upstream revision, Codex harness version and accountable human author were unavailable. The report identifies Codex and GPT-6 from the session context.
