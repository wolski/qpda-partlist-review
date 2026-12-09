---
title: "deprot — Summarisation: AI-assisted part review"
author: "none (AI-assisted, Codex version unknown / GPT-6)"
date: 2026-12-08
qpda:
  schema: 1
  kind: review
  tool: deprot
  part: summarisation
  components:
    - name: DEprot
      repository: https://github.com/sebastian-gregoricchio/DEprot
      version: aadef39325590ac0bb627adf658de331054ec857
      commit: aadef39325590ac0bb627adf658de331054ec857
  harness: "Codex (version unknown)"
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: SUM-STD-DOC
      verdict: "✗"
      reason: "The help identifies the options and scales, but provides no primary MaxLFQ reference or explanation of its statistical assumptions. See 1."
    - criterion: SUM-UNB-LABELS
      verdict: "✗"
      reason: "The Spectronaut reader can use R.Condition as the sample key for all three roll-ups. See 2."
    - criterion: SUM-PRV-LINK
      verdict: "✗"
      reason: "The returned protein-by-sample matrix has no mapping from each estimate to its contributing features. See 3."
    - criterion: SUM-STD-TEST
      verdict: "✗"
      reason: "Sum and median have fixed expected values, but MaxLFQ tests lack expected abundances and dedicated single-peptide and all-missing cases. See 4."
  features:
    - label: "sum or top-N"
      status: "found"
      implementation: "import.external(summarization = \"sum\")"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L408-L419"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/import.external.Rd#L50-L53"
    - label: "median polish or Tukey's median polish"
      status: "not found"
    - label: "MaxLFQ"
      status: "found"
      implementation: "import.external(summarization = \"maxlfq\")"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/internal_functions.import.R#L334-L372"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/import.external.Rd#L50-L53"
    - label: "robust linear model per protein"
      status: "not found"
    - label: "peptide-level model without summarisation"
      status: "not found"
  new_features:
    - label: "Median of precursor or fragment intensities"
      implementation: "import.external(summarization = \"median\")"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L551-L562"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2851-L2851"
  defects:
    - summary: "The help lists default Spectronaut F.PeakArea MaxLFQ results as normalized, but the reader classifies them as raw."
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L526-L537"
    - summary: "The vignette describes the none option as taking an existing protein quantity without recomputation, but the readers average distinct quantities within a protein and sample if the values disagree."
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L394-L406"
  not_run:
    - "DEprot, its tests, examples and build were not run, and dependencies were not installed, as required by qpda-review. Runtime numerical results and the behavior of the delegated iq code remain unverified."
    - "The exact harness version, underlying model ID, accountable reviewer name and skill commit were unavailable in the task metadata."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: deprot
> Part: summarisation
> Components, each to be cloned at the given version:
> - DEprot: https://github.com/sebastian-gregoricchio/DEprot at aadef39325590ac0bb627adf658de331054ec857
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin.

# Method

- Components cloned: DEprot at `aadef39325590ac0bb627adf658de331054ec857`.
- Commands run, verbatim, with their exit status

  - `cat .agents/skills/qpda-review/SKILL.md; ls -la` (exit 0)
  - `git init -q src/DEprot` (exit 0)
  - `cat .agents/skills/qpda-review/references/report-template.md` (exit 0)
  - `rg -A 48 'id: summarisation' .agents/skills/qpda-review/references/partlist.yaml` (exit 0)
  - `ls .agents/skills/qpda-review/references/standards` (exit 0)
  - `git -C src/DEprot fetch -q --depth 1 https://github.com/sebastian-gregoricchio/DEprot aadef39325590ac0bb627adf658de331054ec857` (exit 0)
  - `rg -n 'G1\.0|G1\.3|G5\.4|G5\.8a|G5\.8c' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `cat harness.log` (exit 0)
  - `rg --files --hidden .agents` (exit 0)
  - `git -C src/DEprot checkout -q --detach FETCH_HEAD` (exit 0)
  - `sed -n '60,69p;110,117p;484,502p;524,536p' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `git -C src/DEprot rev-parse HEAD` (exit 0)
  - `rg --files --hidden -g '!.git' src/DEprot` (exit 0)
  - `rg -in 'summari[sz]|maxlfq|median polish|roll.?up|peptide.level|precursor.level|top.?[n3]' src/DEprot -g '!*.html' -g '!*.svg' -g '!*.csv' -g '!*.tsv'` (exit 0)
  - `rg -n 'maxlfq.rollup|summarization ==|summarization %in%|^\.finalize.import|^\.long.to.matrix|^\.filter.long.report' src/DEprot/R` (exit 0)
  - `rg -in 'maxlfq|roll.up|median polish|peptide.level|precursor.level' src/DEprot/README.md src/DEprot/vignettes src/DEprot/tests -g '*.R' -g '*.Rmd' -g '*.md'` (exit 0)
  - `rg -n '^(export\(import|Package:|Version:)' src/DEprot/NAMESPACE src/DEprot/DESCRIPTION` (exit 0)
  - `git -C src/DEprot rev-parse HEAD` (exit 0)
  - `nl -ba src/DEprot/man/import.external.Rd` (exit 0)
  - `nl -ba src/DEprot/man/dot-maxlfq.rollup.Rd` (exit 0)
  - `nl -ba src/DEprot/R/internal_functions.import.R | sed -n '190,268p;299,520p'` (exit 0)
  - `nl -ba src/DEprot/R/import.external.R | sed -n '75,204p;285,437p;475,584p'` (exit 0)
  - `rg -n -A 21 '^(test_that.*(DIA-NN|median|MaxLFQ|Spectronaut|long to|empty|finite)|\.pick.column =)' src/DEprot/tests/testthat/test-import.external.R src/DEprot/tests/testthat/test-import.readers.R src/DEprot/tests/testthat/test-import.internals.R src/DEprot/R/internal_functions.import.R` (exit 0)
  - `rg -n 'imported\$|load.counts2\(|new\(|normalization.method|complete.cases|all\(is.na' src/DEprot/R/internal_functions.import.R src/DEprot/R/load.counts2.R` (exit 0)
  - `rg -il 'median polish|medpolish|Huber|peptide.level|top-?3|Cox et al|10.1074/mcp|10.1093/bioinformatics/btz961' src/DEprot/R src/DEprot/man src/DEprot/vignettes src/DEprot/docs src/DEprot/tests src/DEprot/README.md -g '!*.js' -g '!*.css'` (exit 0)
  - `rg -n -i 'median polish|medpolish|Huber|peptide.level|top-?3|Cox et al|10.1074/mcp|10.1093/bioinformatics/btz961' src/DEprot/vignettes/articles/DEprot.overview.vignette.Rmd src/DEprot/R/timecourse.R` (exit 0)
  - `rg -n -A 34 'duplicate|no finite value' src/DEprot/tests/testthat/test-import.internals.R` (exit 0)
  - `rg -n -A 20 'finalize.import\(imported|normalization.method = if|new\(Class = "DEprot"' src/DEprot/R/import.external.R src/DEprot/R/internal_functions.import.R src/DEprot/R/load.counts2.R` (exit 0)
  - `rg -n -A 10 'already been summarized' src/DEprot/man/import.msstats.Rd` (exit 0)
  - `git -C src/DEprot --no-optional-locks status --short` (exit 0)
  - `rg -n -A 15 'subsetting|subset.to.metadata|metadata\[\[' src/DEprot/R/internal_functions.import.R` (exit 0)
  - `rg -n -A 15 'require.package =|interactive\(' src/DEprot/R/internal_functions.import.R` (exit 0)
  - `rg -n -i 'single.peptide|single.precursor|all.missing|\.long.to.matrix|summarization = "(sum|median|maxlfq)"' src/DEprot/tests` (exit 0)
  - `rg -n 'summari[sz]ation|Cite' src/DEprot/README.md src/DEprot/NEWS.md src/DEprot/inst/CITATION` (exit 0)
  - `git --version` (exit 0)
  - `rg -n -A 94 '^##  \.long.to.matrix' src/DEprot/tests/testthat/test-import.internals.extra.R` (exit 0)
  - `rg -n -A 17 '^Precursor-level reports' src/DEprot/vignettes/articles/DEprot.overview.vignette.Rmd` (exit 0)
  - `rg -n '"iq"|MaxLFQ|Pham|Cox, J' src/DEprot/renv.lock src/DEprot/NEWS.md src/DEprot/DESCRIPTION src/DEprot/inst/CITATION` (exit 0)
  - `rg -n 'codex' .agents/skills/qpda-review -g '*.md'` (exit 1)
  - `rg -n -A 17 '### ------------------------------------------------------------------- build the object' src/DEprot/R/internal_functions.import.R` (exit 0)
  - `rg -n -i 'precursor|peptide|fragment' src/DEprot/R -g '!import.external.R' -g '!internal_functions.import.R' -g '!import.msstats.R'` (exit 0)
  - `git -C src/DEprot --no-optional-locks status --short` (exit 0)

- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

DEprot rolls up long DIA-NN and Spectronaut reports by sum, median, or MaxLFQ. The review found gaps in method documentation, contributor provenance, and test coverage. In the Spectronaut reader, a condition column can supply the sample key used for the roll-up.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| SUM-STD-DOC | ✗ | The help identifies the options and scales, but provides no primary MaxLFQ reference or explanation of its statistical assumptions. See 1. |
| SUM-UNB-LABELS | ✗ | The Spectronaut reader can use R.Condition as the sample key for all three roll-ups. See 2. |
| SUM-PRV-LINK | ✗ | The returned protein-by-sample matrix has no mapping from each estimate to its contributing features. See 3. |
| SUM-STD-TEST | ✗ | Sum and median have fixed expected values, but MaxLFQ tests lack expected abundances and dedicated single-peptide and all-missing cases. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| sum or top-N | found | [`import.external(summarization = "sum")`](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L408-L419), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/import.external.Rd#L50-L53) |
| median polish or Tukey's median polish | not found | |
| MaxLFQ | found | [`import.external(summarization = "maxlfq")`](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/internal_functions.import.R#L334-L372), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/import.external.Rd#L50-L53) |
| robust linear model per protein | not found | |
| peptide-level model without summarisation | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| Median of precursor or fragment intensities | [`import.external(summarization = "median")`](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L551-L562) |

# Details

## 1. SUM-STD-DOC: Method references and assumptions

The import help lists the three roll-ups, the intensity scale, and the report filters. The vignette identifies the `iq` dependency for MaxLFQ and describes sum and median as collapsing precursors within protein groups. The internal help specifies the identifiers and intensity column expected by MaxLFQ and describes the log2 output. The documentation gives neither a primary publication for MaxLFQ (G1.0) nor its assumptions about comparing shared features across runs (G1.3). The sum and median descriptions also omit that the implementation aggregates individual retained rows independently for each protein and sample, without first reducing repeated measurements of the same precursor to one value.

- [Import options and report filters](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/import.external.Rd#L45-L59)
- [Import scales](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/import.external.Rd#L110-L124)
- [Roll-up description in the overview vignette](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2851-L2859)
- [MaxLFQ helper documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/dot-maxlfq.rollup.Rd#L18-L40)
- [Row selection and aggregation by protein and sample](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/internal_functions.import.R#L210-L245)

## 2. SUM-UNB-LABELS: Condition labels in the sample key

The two report readers receive protein, sample, quantity and filtering arguments. The public entry point passes experimental metadata to finalization after the readers return. DIA-NN defaults to a run or file-name column. The Spectronaut reader looks for `R.FileName`, `R.Raw.File.Name`, `R.Label`, then `R.Condition`. The automatic picker selects the first available candidate. If it selects `R.Condition`, sum and median aggregate all retained rows under the protein and condition pair, while MaxLFQ receives the condition as its sample ID and cannot distinguish individual runs sharing the label. The help describes the parameter as a run/sample column and gives no condition-specific handling.

- [Dispatch to the readers before finalization](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L167-L186)
- [Metadata passed to finalization](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L211-L219)
- [DIA-NN identifier selection](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L362-L382)
- [Spectronaut sample-key fallback](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L504-L517)
- [Automatic column selection](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/internal_functions.import.R#L167-L186)
- [Spectronaut MaxLFQ sample key](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L526-L537)
- [Spectronaut sum and median sample key](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L551-L562)
- [MaxLFQ preprocessing and estimation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/internal_functions.import.R#L345-L372)
- [Sample ID documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/import.external.Rd#L45-L53)

## 3. SUM-PRV-LINK: Contributing feature identifiers

Sum and median reduce the input to protein ID, sample ID and intensity before aggregation. MaxLFQ passes precursor or fragment identifiers to `iq` and returns only the estimate matrix. Finalization forwards the counts, sample metadata and method information to `load.counts2()`, which stores the protein-level matrices. The method string can identify the roll-up and quantity column for a normalized import. The original contributor IDs and a per-value mapping are absent from the returned object.

- [Long-table reduction and aggregation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/internal_functions.import.R#L210-L245)
- [MaxLFQ input columns and matrix return](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/internal_functions.import.R#L345-L372)
- [Method information retained for normalized imports](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/internal_functions.import.R#L505-L513)
- [Object construction arguments](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/internal_functions.import.R#L527-L538)
- [DEprot object slots populated at construction](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/load.counts2.R#L332-L350)

## 4. SUM-STD-TEST: Correctness and edge-case coverage

The long-table helper tests assert exact sum and median values on fixed data (G5.4). They also assert an error when every input quantity is missing or every zero is discarded, while finalization separately tests rejection of empty matrices (G5.8a, G5.8c). The helper's numeric-text fixture checks a protein-sample cell with one observation. The MaxLFQ helper test checks matrix type and identifiers, and the public import test checks class and log base. No MaxLFQ test was found with a numerical reference estimate, a single identified precursor or peptide per protein, or all-missing inputs.

- [Exact sum and median assertions](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-import.internals.extra.R#L246-L260)
- [Cell with a single observation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-import.internals.extra.R#L263-L274)
- [Empty-after-filtering check](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-import.internals.extra.R#L234-L243)
- [All-missing quantities check](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-import.internals.R#L115-L123)
- [Empty counts checks](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-import.internals.R#L209-L219)
- [MaxLFQ helper output assertions](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-import.internals.R#L145-L165)
- [MaxLFQ public entry point assertions](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-import.external.R#L67-L80)

# Defects noticed

- The documented default Spectronaut MaxLFQ quantity is `F.PeakArea`, listed as normalized. The reader infers normalized only when the selected column name contains `Normalized`, so the default `F.PeakArea` is inferred as raw. [Help table](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/import.external.Rd#L110-L119), [reader](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L526-L537).
- For `summarization = "none"`, the vignette says the existing protein-level quantity is reused without recomputation. Both readers deduplicate triples of protein ID, sample ID and quantity, then take the mean when more than one distinct value remains for a protein-sample pair. [Vignette](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2851-L2851), [DIA-NN reader](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L394-L406), [Spectronaut reader](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L539-L549).

# Not run

- DEprot, its tests, examples and build were not run, and dependencies were not installed, as required by qpda-review. Runtime numerical results and the behavior of the delegated iq code remain unverified.
- The exact harness version, underlying model ID, accountable reviewer name and skill commit were unavailable in the task metadata.
