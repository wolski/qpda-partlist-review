---
title: "normalyzerde — UI: AI-assisted part review"
author: "Wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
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
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: UI-REP-EXPORT
      verdict: "not claimed"
      reason: "The reviewed component contains no interface at all; the online server the README links to lives outside this repository and its code was not provided. See 1."
  features:
    - label: graphical configuration
      status: "not found"
    - label: web application
      status: "unclear"
      note: "The README documents an online server at https://quantitativeproteomics.org/normalyzerde, but the server's code is not part of this repository: the package has no web/GUI dependencies and no server source. I could not inspect what the server offers, only that the README says it runs NormalyzerDE."
      implementation: "none found in the component; README points to an external server"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/DESCRIPTION#L16-L36"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L15-L21"
    - label: interactive result exploration
      status: "not found"
  new_features: []
  defects: []
  not_run:
    - "The online server at https://quantitativeproteomics.org/normalyzerde (and the alternate URL) could not be checked: its code is not part of the provided component and the review is restricted to the cloned repositories."
    - "The package was not installed or executed; no report output was generated, so the static-PDF character of the reports is judged from the plotting code and documentation only."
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

qpda-review, from local plugin (`<repository>/skills/qpda-review`), commit not recorded.

# Method

- Components cloned: NormalyzerDE at 172959e0bd190b656dd78f94e7cf3799df61f06d
- Commands run, verbatim, with their exit status:
  - `git init -q src/NormalyzerDE && git -C src/NormalyzerDE fetch -q --depth 1 https://github.com/ComputationalProteomics/NormalyzerDE 172959e0bd190b656dd78f94e7cf3799df61f06d && git -C src/NormalyzerDE checkout -q --detach FETCH_HEAD && git -C src/NormalyzerDE rev-parse HEAD` (exit 0)
  - `ls src/NormalyzerDE` (exit 0)
  - `ls src/NormalyzerDE/R src/NormalyzerDE/inst src/NormalyzerDE/vignettes src/NormalyzerDE/man src/NormalyzerDE/tests` (exit 0)
  - `grep -rniE "shiny|react|angular|vue|dash|flask|django|plotly|htmlwidget|javascript|d3\.|bokeh" src/NormalyzerDE/R src/NormalyzerDE/DESCRIPTION src/NormalyzerDE/vignettes src/NormalyzerDE/README.md` (exit 0; only unrelated "dash" matches in a contrast-string error message and vignette text)
  - `grep -rniE "server|web|online|gui|interactive|browser" src/NormalyzerDE/README.md src/NormalyzerDE/DESCRIPTION src/NormalyzerDE/vignettes/vignette.Rmd` (exit 0; only README server mentions)
  - `grep -rniE "html|report" src/NormalyzerDE/R/*.R` (exit 0; PDF/PNG report documentation)
  - `nl -ba` reads of README.md, DESCRIPTION, R/NormalyzerDE.R, R/generatePlots.R, R/calculateStatistics.R (exit 0), plus full reads of vignette.Rmd and README.md
  - `grep -rniE "shiny|golem|www|app\.R|server\.R" src/NormalyzerDE -l` (exit 0; only a "www.bioconductor.org" URL match in README)
  - `date +%F` (exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

The reviewed component is a pure R package whose entry points (`normalyzer`, `normalyzerDE`) are function calls or `Rscript` one-liners, and whose results are evaluated through static PDF or PNG reports; it contains no graphical configuration, no web application code, and no interactive result exploration. The README points to an online server running NormalyzerDE, but that server lives in a separate codebase that was not provided as a component, so the UI part is largely outside this repository: one feature row is unclear (the claimed web server), two are not found, and the single UI criterion is not claimed within the reviewed component.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| UI-REP-EXPORT | not claimed | The component contains no interface whose settings could be recorded or rerun; the claimed online server is external code. See 1. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| graphical configuration | not found | |
| web application | unclear | README documents an [online server](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L15-L21), but the [package dependencies and sources](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/DESCRIPTION#L16-L36) contain no web/GUI code; the server code is in a separate repository that was not provided, so its offering could not be inspected. |
| interactive result exploration | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| none | |

# Details

## 1. UI-REP-EXPORT: settings recorded from the interface and rerunnable without it

The criterion asks that settings chosen in the interface are recorded with the results and can be rerun without the interface. The reviewed component offers no interface: the package's entry points are the R functions [`normalyzer`](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L86-L113) and `normalyzerDE`, invoked from an R session or `Rscript` (README "Executing from command line"), and the [vignette](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd) documents only this scripted use. A search for web or GUI frameworks (shiny, plotly, htmlwidgets, flask, django, etc.) across `R/`, `DESCRIPTION`, the vignette and the README found no matches, and the [Imports/Suggests list](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/DESCRIPTION#L16-L36) contains no web or GUI dependency.

The only interface the tool claims is the [online server named in the README](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L15-L21), whose code is not part of this repository and was not provided as a component. Nothing in the reviewed component documents whether that interface records its settings with the results or how a run could be rerun without it, so the criterion is not claimed within this part as provided.

# Defects noticed

- none

# Not run

- The online server at https://quantitativeproteomics.org/normalyzerde (and the alternate URL) could not be checked: its code is not part of the provided component and the review is restricted to the cloned repositories.
- The package was not installed or executed; no report output was generated, so the static-PDF character of the reports is judged from the plotting code and documentation only.