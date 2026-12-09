---
title: "normalyzerde — UI: AI-assisted part review"
author: "witold (AI-assisted, claude-code unknown / claude-opus-5-5)"
date: 2026-12-08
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
  harness: claude-code unknown
  model: claude-opus-5-5
  skill: qpda-review
  verdicts:
    - criterion: UI-REP-EXPORT
      verdict: "not claimed"
      reason: "The reviewed component contains no graphical or web interface code; the online server named in the README is not part of this repository. See 1."
  features:
    - label: graphical configuration
      status: "not found"
    - label: web application
      status: "unclear"
      implementation: "Online server at quantitativeproteomics.org/normalyzerde (external; not in this repository)"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L15-L21"
      note: "The README states an online server runs NormalyzerDE, but the reviewed repository contains no web-application code (no Shiny, server or UI files; DESCRIPTION imports no web framework). The server's code was not among the given components, so it could not be inspected."
    - label: interactive result exploration
      status: "not found"
  new_features: []
  defects: []
  not_run:
    - "The NormalyzerDE web server (quantitativeproteomics.org/normalyzerde, normalyzerde.serve.scilifelab.se) is not in the given component repository; its code was not provided, so its interface, settings export and rerun behaviour could not be reviewed. No network access beyond cloning the given repository was used."
    - "Harness version could not be determined: running `claude --version` required approval in the unattended session."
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

qpda-review, from local plugin (qpda-partlist-review) at unknown commit.

# Method

- Components cloned: NormalyzerDE at 172959e0bd190b656dd78f94e7cf3799df61f06d
- Commands run, verbatim, with their exit status:
  - `git init -q src/NormalyzerDE && git -C src/NormalyzerDE fetch -q --depth 1 https://github.com/ComputationalProteomics/NormalyzerDE 172959e0bd190b656dd78f94e7cf3799df61f06d && git -C src/NormalyzerDE checkout -q --detach FETCH_HEAD && git -C src/NormalyzerDE rev-parse HEAD` (0)
  - `grep -n "id: ui" -A 80 <skill>/references/partlist.yaml` (0)
  - `cat <skill>/references/report-template.md` (0)
  - `find src/NormalyzerDE -type f -not -path "*/.git/*"` (0)
  - `grep -n "ui:" -A 20 <skill>/references/features.md` (1, no match)
  - `grep -rniE "shiny|web|gui|interactive|server|graphical|browser|plotly" src/NormalyzerDE --include=*.R ...` (1, zsh glob error, no search run)
  - `grep -n -i -B2 -A12 "^## UI\|^### UI\|graphical configuration" <skill>/references/features.md` (0)
  - `grep -rniE "shiny|web|gui|interactive|server|graphical|browser|plotly|quantitativeproteomics" src/NormalyzerDE --exclude-dir=.git --exclude-dir=extdata --exclude-dir=data --exclude-dir=testdata` (0)
  - `nl -ba src/NormalyzerDE/README.md` (0)
  - `nl -ba src/NormalyzerDE/R/NormalyzerStatistics.R | sed -n 330,375p` (0)
  - `nl -ba src/NormalyzerDE/DESCRIPTION` (0)
  - `nl -ba src/NormalyzerDE/R/generatePlots.R | sed -n 270,300p` (0)
  - `grep -niE "server|online|web|url|http" src/NormalyzerDE/vignettes/vignette.Rmd src/NormalyzerDE/_pkgdown.yml src/NormalyzerDE/inst/CITATION src/NormalyzerDE/NEWS` (0)
  - `claude --version` (refused: approval required)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

The NormalyzerDE repository at this commit is an R/Bioconductor package with a function-call and `Rscript` interface only. It contains no graphical, Shiny or web-application code. The README points to an online NormalyzerDE server, but that server's code is not in the reviewed component. With no interface code to review, the single UI criterion is "not claimed". The web application row is "unclear" because the documentation claims it but there is no code to check.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| UI-REP-EXPORT | not claimed | The reviewed component contains no graphical or web interface code; the online server named in the README is not part of this repository. See 1. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| graphical configuration | not found | |
| web application | unclear | The README names an external online server ([documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L15-L21)), but this repository has no web-application code |
| interactive result exploration | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| none | |

# Details

## 1. UI-REP-EXPORT: no interface in the reviewed component

The full file list of the repository has only `R/`, `man/`, `tests/`, `vignettes/`, `inst/` and `data/`. It has no `app.R`, `ui.R`/`server.R`, `inst/shiny` or web assets. A repository-wide search for shiny, gui, web, server, browser, interactive and plotly found no interface code. The package's imports include no UI framework. The documented entry points are the R functions `normalyzer()` and `normalyzerDE()`, also called through `Rscript` from the command line. The README says an online server runs NormalyzerDE. The only reference to such a server inside the code is a docstring for the internal `verifyContrasts`, which says it is "mainly meant to verify strings received during server usage". That is input validation in the package, not interface code. The interface whose settings this criterion concerns is not in the component under review, so the criterion is not claimed here.

- [README: online server and function/Rscript entry points](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L15-L21)
- [README: command-line execution via Rscript](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L63-L70)
- [DESCRIPTION: imports, no UI framework](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/DESCRIPTION#L16-L36)
- [verifyContrasts: "mainly meant to verify strings received during server usage"](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L337-L366)

# Defects noticed

- none

# Not run

- The NormalyzerDE web server (quantitativeproteomics.org/normalyzerde, normalyzerde.serve.scilifelab.se) is not in the given component repository. Its code was not provided, so its interface, settings export and rerun behaviour could not be reviewed. No network access beyond cloning the given repository was used.
- Harness version could not be determined: running `claude --version` required approval in the unattended session.
