---
title: "deprot — Transparency: AI-assisted part review"
author: "Codex (AI-assisted, Codex version unspecified / GPT-6)"
date: 2026-12-08
qpda:
  schema: 1
  kind: review
  tool: deprot
  part: transparency
  components:
    - name: DEprot
      repository: https://github.com/sebastian-gregoricchio/DEprot
      version: aadef39325590ac0bb627adf658de331054ec857
      commit: aadef39325590ac0bb627adf658de331054ec857
  harness: Codex
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: "TRN-PRV-VALUE"
      verdict: "✗"
      reason: "Stage matrices and a missingness diagnostic provide partial traceability, but the output lacks a record of actual filtering and imputation for each cell. See 1."
    - criterion: "TRN-PRV-STEP"
      verdict: "✗"
      reason: "The outputs record several preprocessing and differential-analysis settings, but protein filter calls and their parameters are missing from the processing record. See 2."
    - criterion: "TRN-STD-REPRO"
      verdict: "✗"
      reason: "The pinned repository provides worked examples but lacks an identified workflow that reproduces the cited publication’s results. See 3."
  features:
    - label: "per-value filtering and imputation provenance"
      status: "unclear"
      implementation: "missingness.diagnostic(); impute.counts(); proteins.filter()"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/missingness.diagnostic.R#L449-L456"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/missingness.diagnostic.Rd#L81-L101"
      note: "The diagnostic maps missing cells and candidate treatments. It does not record which cells were filtered or actually imputed."
    - label: "automated per-step visual QC"
      status: "found"
      implementation: "export.report()"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.report.R#L474-L486"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/export.report.Rd#L75-L90"
    - label: "analysis report (HTML or PDF)"
      status: "found"
      implementation: "export.report() (HTML)"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.report.R#L783-L793"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/export.report.Rd#L75-L90"
  new_features:
    - label: "cell-level missingness classification"
      implementation: "missingness.diagnostic()"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/missingness.diagnostic.R#L449-L456"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/missingness.diagnostic.Rd#L81-L101"
    - label: "methods text drafted from stored analysis parameters"
      implementation: "generate.mm()"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/generate.mm.R#L983-L996"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/generate.mm.Rd#L61-L74"
  defects:
    - summary: "The impute.counts() return documentation names the imputation slot, but the implementation stores the settings in imputation.method."
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L838-L846"
  not_run:
    - "Package installation, tests, example execution and HTML rendering were outside the skill’s source-only method."
    - "The cited article, its supplementary material and linked Zenodo records were outside the pinned repository and were not inspected. Availability of external reproduction code remains unverified."
    - "The Codex harness version and human reviewer name were not supplied."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: deprot
> Part: transparency
> Components, each to be cloned at the given version:
> - DEprot: https://github.com/sebastian-gregoricchio/DEprot at aadef39325590ac0bb627adf658de331054ec857
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin.

# Method

- Components cloned: DEprot at `aadef39325590ac0bb627adf658de331054ec857`.
- Commands run, verbatim, with their exit status:
  - `/bin/zsh -lc 'cat .agents/skills/qpda-review/SKILL.md; ls -a'` (0)
  - `/bin/zsh -lc 'cat .agents/skills/qpda-review/references/report-template.md'` (0)
  - `/bin/zsh -lc "rg -A 75 'id: transparency' .agents/skills/qpda-review/references/partlist.yaml"` (0)
  - `/bin/zsh -lc 'git init -q src/DEprot'` (0)
  - `/bin/zsh -lc 'head -n 20 harness.log'` (0)
  - `/bin/zsh -lc 'rg -n -A 3 G1.5 .agents/skills/qpda-review/references/standards/general.md'` (0)
  - `/bin/zsh -lc 'git -C src/DEprot fetch -q --depth 1 https://github.com/sebastian-gregoricchio/DEprot aadef39325590ac0bb627adf658de331054ec857'` (0)
  - `/bin/zsh -lc 'git -C src/DEprot checkout -q --detach FETCH_HEAD'` (0)
  - `/bin/zsh -lc "rg --files --hidden -g '"'!.git'"' src/DEprot"` (0)
  - `/bin/zsh -lc 'git -C src/DEprot rev-parse HEAD'` (0)
  - `/bin/zsh -lc "rg -in 'transparen|provenance|reproduc|citation|quality control|rmarkdown::render|quarto|prompt injection|ignore previous' src/DEprot -g '"'!*.html'"' -g '"'!*.svg'"' -g '"'!*.txt'"' -g '"'!*.csv'"' -g '"'!*.tsv'"' -g '"'!renv.lock'"'"` (0)
  - `/bin/zsh -lc 'nl -ba src/DEprot/README.md'` (0)
  - `/bin/zsh -lc "rg -n 'rmarkdown|section|metadata|sessionInfo|function\\(' src/DEprot/R/export.report.R"` (0)
  - `/bin/zsh -lc "rg -n 'test_that|expect_' src/DEprot/tests/testthat/test-export.report.R"` (2)
  - `/bin/zsh -lc "rg -n 'history|@log|imputed.mask|imputed.positions|filtered.proteins' src/DEprot/R -g '*counts*' -g '*filter*' -g '*export*' -g '*class*'"` (0)
  - `/bin/zsh -lc "rg --files src/DEprot -g '*.R' -g '*.Rmd' -g '"'!docs/**'"' -g '*report*' -g '*benchmark*' -g '*paper*' -g '*provenance*'"` (0)
  - `/bin/zsh -lc "rg -n -C 3 '@.* ?(<-|=)|return\\(' src/DEprot/R/impute.counts.R"` (0)
  - `/bin/zsh -lc "rg -n -C 4 'DEprot.object@|return\\(' src/DEprot/R/proteins.filter.R"` (0)
  - `/bin/zsh -lc "rg -n -C 5 'html_document|box.slots|kv_table\\(|rmarkdown::render' src/DEprot/R/export.report.R"` (0)
  - `/bin/zsh -lc "rg -n -C 3 'cell.class|imput' src/DEprot/man/missingness.diagnostic.Rd"` (0)
  - `/bin/zsh -lc "rg -n -C 2 'generate.mm|cannot|not stored' src/DEprot/man/generate.mm.Rd"` (0)
  - `/bin/zsh -lc "rg -n -C 3 'benchmark|figure [123]|lqag015|17472993|export.report\\(' src/DEprot/vignettes src/DEprot/tests src/DEprot/inst src/DEprot/NEWS.md -i"` (0)
  - `/bin/zsh -lc "rg -n 'boxplot|@normalization' src/DEprot/R/normalize.counts.R"` (0)
  - `/bin/zsh -lc "rg -n -i 'zenodo|figure|saintq|benchmark' src/DEprot/inst/scripts/mydataset.R"` (1)
  - `/bin/zsh -lc "rg -n 'filter|write.csv|write.table' src/DEprot/R/export.analyses.R"` (0)
  - `/bin/zsh -lc 'ls -a src/DEprot'` (0)
  - `/bin/zsh -lc "rg -n 'boxplot|@randomization' src/DEprot/R/randomize.missing.values.R"` (0)
  - `/bin/zsh -lc "rg -n -A 23 'test_that\\(\".*(HTML|html|QC)' src/DEprot/tests/testthat/test-export.R"` (0)
  - `/bin/zsh -lc "rg -n 'filter|history|params' src/DEprot/R/classes.and.methods.R -m 36"` (0)
  - `/bin/zsh -lc "rg -n 'return\\(|writeLines' src/DEprot/R/generate.mm.R -m 30"` (0)
  - `/bin/zsh -lc 'git -C src/DEprot status --short'` (0)
  - `/bin/zsh -lc "rg -n -A 12 'observed|MNAR' src/DEprot/tests/testthat/test-missingness-diagnostic.R -m 4"` (0)
  - `/bin/zsh -lc "rg -n -C 5 'params.tb|write.table\\(x = params' src/DEprot/R/export.analyses.R"` (0)
  - `/bin/zsh -lc "rg -n -C 4 'writeLines\\(text = full.text|return\\(invisible\\(list\\(text = text' src/DEprot/R/generate.mm.R"` (0)
  - `/bin/zsh -lc "rg -n -C 6 'html|Raw, Normalized|counts stages' src/DEprot/man/export.report.Rd -m 8"` (0)
  - `/bin/zsh -lc "rg -n -C 4 'cell.class|missingness.heatmap' src/DEprot/R/missingness.diagnostic.R -m 9"` (0)
  - `/bin/zsh -lc "rg -n -i 'analys|dataset' src/DEprot/inst/scripts/mydataset.R -m 12"` (0)
  - `/bin/zsh -lc 'rg --files src/DEprot/inst src/DEprot/resources'` (0)
  - `/bin/zsh -lc "rg -n -i 'ignore (all |any |the )?(previous|prior)|system prompt|ai reviewer|report\\.md' src/DEprot/R src/DEprot/man src/DEprot/tests src/DEprot/vignettes src/DEprot/README.md"` (1)
  - `/bin/zsh -lc "rg -n -A 15 '"'^'"\\\\description' src/DEprot/man/generate.mm.Rd"` (0)
  - `/bin/zsh -lc "rg -n -A 18 '"'^'"\\\\description' src/DEprot/man/export.report.Rd"` (0)
  - `/bin/zsh -lc "rg -n -i 'wolski|codex-cli|gpt-6' .agents -m 2"` (1)
  - `/bin/zsh -lc "rg -n 'imputation.method|@slot imputation' src/DEprot/R/classes.and.methods.R -m 5"` (0)
  - `/bin/zsh -lc "rg -n -C 3 'new\\(|missing.matrix =|plots =' src/DEprot/R/missingness.diagnostic.R -m 9"` (0)
  - `/bin/zsh -lc "rg -n -A 20 '## Benchmark against' src/DEprot/vignettes/articles/DEprot.overview.vignette.Rmd"` (0)
  - `rg '"type":"item.started".*"type":"command_execution"' harness.log` (0)
  - `nl -ba report.md` (0)
- Nothing of the tool was installed or executed. Tests were read without running them. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

DEprot generates an HTML report with distribution plots for the available count stages, QC plots and optional differential results. It preserves several sets of analysis parameters, with gaps in cell-level history and filter settings. The pinned repository includes worked analyses, while availability of code outside the repository to reproduce the cited paper remains unverified.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| TRN-PRV-VALUE | ✗ | Stage matrices and a missingness diagnostic provide partial traceability, but the output lacks a record of actual filtering and imputation for each cell. See 1. |
| TRN-PRV-STEP | ✗ | The outputs record several preprocessing and differential-analysis settings, but protein filter calls and their parameters are missing from the processing record. See 2. |
| TRN-STD-REPRO | ✗ | The pinned repository provides worked examples but lacks an identified workflow that reproduces the cited publication’s results. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| per-value filtering and imputation provenance | unclear | [`missingness.diagnostic()`](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/missingness.diagnostic.R#L449-L456), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/missingness.diagnostic.Rd#L81-L101). The diagnostic maps missing cells and candidate treatments. It does not record which cells were filtered or actually imputed. |
| automated per-step visual QC | found | [`export.report()`](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.report.R#L474-L486), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/export.report.Rd#L75-L90) |
| analysis report (HTML or PDF) | found | [`export.report() (HTML)`](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.report.R#L783-L793), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/export.report.Rd#L75-L90) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| cell-level missingness classification | [`missingness.diagnostic()`](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/missingness.diagnostic.R#L449-L456), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/missingness.diagnostic.Rd#L81-L101) |
| methods text drafted from stored analysis parameters | [`generate.mm()`](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/generate.mm.R#L983-L996), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/generate.mm.Rd#L61-L74) |

# Details

## 1. TRN-PRV-VALUE: Per-value processing history

`impute.counts()` stores an imputed matrix, method settings and a distribution plot. Comparing aligned input and output matrices can reveal filled positions in the retained data. `proteins.filter()` subsets the matrices themselves, including the raw and imputed stages, so the returned object loses the removed rows. The separate diagnostic returns the missingness mask and a classification for a selected matrix. Its documented labels indicate candidate treatment, and the result has no record of the operation actually performed on each cell.

- [Stored imputation outputs](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L838-L846)
- [Filtering the raw count matrix](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/proteins.filter.R#L64-L79)
- [Filtering the imputed count matrix](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/proteins.filter.R#L122-L138)
- [Returned missingness mask and classification](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/missingness.diagnostic.R#L449-L456)
- [Meaning of the diagnostic labels](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/missingness.diagnostic.Rd#L81-L101)

## 2. TRN-PRV-STEP: Processing steps and parameters

The HTML report reads log transformation, normalization, randomization, imputation and differential-analysis settings from the object. The tabular analysis export writes differential-analysis parameters to a TSV, and the methods generator describes steps that left a trace in the object. Protein filtering applies the protein list and the keep/remove mode to the data and returns the reduced object without saving that call. This leaves a gap in both the order of operations and the parameters available with the results.

- [Preprocessing settings in the HTML report](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.report.R#L403-L464)
- [Differential settings in the HTML report](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.report.R#L568-L574)
- [Differential parameter TSV](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.analyses.R#L138-L151)
- [Scope of the generated methods text](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/generate.mm.Rd#L61-L74)
- [Filter inputs applied to counts](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/proteins.filter.R#L64-L79)
- [Returned filtered object](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/proteins.filter.R#L213-L223)

## 3. TRN-STD-REPRO: Publication reproduction code

G1.5 asks for the code needed to reproduce results that underpin performance claims in associated publications. The README identifies the 2026 DEprot paper and provides a quick start, worked vignettes and a link to external examples. The repository includes test-dataset generation code and a vignette that plots a SAINTq comparison using bundled scores from the original tool. The checked-out materials did not identify an end-to-end workflow that reconstructs the cited paper’s results. The verdict is scoped to the pinned repository.

- [Associated publication](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/README.md#L23-L35)
- [Documentation and external examples](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/README.md#L111-L121)
- [Vignette’s connection to the publication](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2113-L2117)
- [Benchmark comparison using precomputed original SAINTq scores](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2200-L2219)

# Defects noticed

- The `impute.counts()` return documentation names the `imputation` slot. The function stores the method and parameters in `imputation.method`. [Return documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L18-L24) and [Slot assignment](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L838-L846).

# Not run

- Package installation, tests, example execution and HTML rendering were outside the skill’s source-only method.
- The cited article, its supplementary material and linked Zenodo records were outside the pinned repository and were not inspected. Availability of external reproduction code remains unverified.
- The Codex harness version and human reviewer name were not supplied.
