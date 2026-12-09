---
title: "normalyzerde — UI: AI-assisted part review"
author: "AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: normalyzerde
  part: ui
  components:
    - name: NormalyzerDE
      repository: https://github.com/ComputationalProteomics/NormalyzerDE
      version: 172959e0bd190b656dd78f94e7cf3799df61f06d
      commit: 172959e0bd190b656dd78f94e7cf3799df61f06d
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: UI-REP-EXPORT
      verdict: "not claimed"
      reason: "The repository is an R/Bioconductor package exposing command-line functions; it provides no graphical or web interface, so the criterion about recording interface settings does not apply. See 1."
  features:
    - label: graphical configuration
      status: "not found"
    - label: web application
      status: "unclear"
      implementation: "external web server referenced in the README (not present in this repository)"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L15-L21"
      note: "The README documents an online server at https://quantitativeproteomics.org/normalyzerde (and a mirror), but no implementing code (Shiny/plumber or other) is present in this repository at the pinned commit, so the web application cannot be inspected."
    - label: interactive result exploration
      status: "not found"
  new_features: []
  defects:
    - summary: "Error message refers to a parameter 'summarizedExp' that does not exist; the argument is named 'experimentObj'."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L117-L118"
  not_run:
    - "The external web application at https://quantitativeproteomics.org/normalyzerde (and its mirror) is not in the repository and was not inspected; whether its interface records settings for re-running without the interface could not be checked."
    - "Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: normalyzerde
> Part: ui
> Components, each to be cloned at the given version:
> - NormalyzerDE: https://github.com/ComputationalProteomics/NormalyzerDE at 172959e0bd190b656dd78f94e7cf3799df61f06d
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from a local plugin (skill directory `<repository>/skills/qpda-review`); commit not recorded.

# Method

- Components cloned: NormalyzerDE at `172959e0bd190b656dd78f94e7cf3799df61f06d` (the pinned commit SHA).
- Commands run, verbatim, with exit status:
  - `git init -q src/NormalyzerDE && git -C src/NormalyzerDE fetch -q --depth 1 https://github.com/ComputationalProteomics/NormalyzerDE 172959e0bd190b656dd78f94e7cf3799df61f06d && git -C src/NormalyzerDE checkout -q --detach FETCH_HEAD && git -C src/NormalyzerDE rev-parse HEAD` → exit 0, output `172959e0bd190b656dd78f94e7cf3799df61f06d`
  - Read-only inspections with `cat -n`, `nl -ba`, `grep -rniE`, `find` over `R/`, `man/`, `tests/testthat/`, `vignettes/`, `README.md`, `DESCRIPTION`, `NAMESPACE`, `NEWS`, `_pkgdown.yml` — all exit 0.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repository were modified.

# Headline

The NormalyzerDE repository is an R/Bioconductor package whose entry points are command-line functions (`normalyzer`, `normalyzerDE`); it contains no graphical or web interface code. The README points to an external online server, but that server's code is not part of the repository, so the web application cannot be inspected. Accordingly no UI feature is found in the repository (the web application is "unclear"), and the single UI criterion is not claimed.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| UI-REP-EXPORT | not claimed | The repository provides no graphical or web interface, so recording interface settings does not apply. See 1. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| graphical configuration | not found | |
| web application | unclear | README documents an online server ([README.md#L15-L21](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L15-L21)), but no implementing code is in the repository |
| interactive result exploration | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| (none) | |

# Details

## 1. UI-REP-EXPORT: interface settings recording

The UI criterion concerns settings chosen in a graphical or web interface. NormalyzerDE's repository exposes no such interface. Its two documented entry points are R functions that take every setting as a function argument (`jobName`, `designPath`, `dataPath`, `comparisons`, `outputDir`, `type`, `condCol`, `batchCol`, `sigThres`, `writeReportAsPngs`, etc.), rather than a graphical configuration. The workflow is driven by `normalyzer` and `normalyzerDE` in `R/NormalyzerDE.R`.

- [normalyzer entry point](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L86-L199) and [its man page](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/normalyzer.Rd#L6-L34) — all configuration is via R arguments.
- [normalyzerDE entry point](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L268-L321) and [its man page](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/normalyzerDE.Rd#L7-L26).

The results are written as static files: tab-separated matrices and a PDF (or PNG) report.

- [writeNormalizedDatasets writes TSV matrices](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/outputUtils.R#L21-L91).
- [setupPlotting opens a PDF report](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/generatePlots.R#L194-L206) and [generatePlots lays out static report pages](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/generatePlots.R#L107-L141).

A search of the whole tree found no Shiny/plumber/web-server code, and the package dependencies contain no UI framework ([DESCRIPTION Imports/Suggests](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/DESCRIPTION#L16-L36)).

The only claim of a web interface is the README's pointer to an external online server ([README.md#L15-L21](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L15-L21)), whose code is not in this repository and was not inspected. Because the tool offers no graphical or web interface within the reviewed repository, the criterion about recording interface settings is not claimed.

# Defects noticed

- The error message for missing input says the alternative argument is `'summarizedExp'`, but the argument is actually named `experimentObj` in both `normalyzer` and `normalyzerDE`. ([R/NormalyzerDE.R#L117-L118](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L117-L118), [R/NormalyzerDE.R#L275-L276](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L275-L276))

# Not run

- The external web application at https://quantitativeproteomics.org/normalyzerde (and its mirror) is not in the repository and was not inspected; whether its interface records settings for re-running without the interface could not be checked.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
