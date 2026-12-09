---
title: "deprot — UI: AI-assisted part review"
author: "qpda part-list reviewer (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: deprot
  part: ui
  components:
    - name: DEprot
      repository: https://github.com/sebastian-gregoricchio/DEprot
      version: aadef39325590ac0bb627adf658de331054ec857
      commit: aadef39325590ac0bb627adf658de331054ec857
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: UI-REP-EXPORT
      verdict: "not claimed"
      reason: "DEprot offers no interface: no graphical configuration, no web application, no interactive exploration; settings are plain R function arguments. See 1."
  features:
    - label: graphical configuration
      status: "not found"
    - label: web application
      status: "not found"
    - label: interactive result exploration
      status: "not found"
  new_features: []
  defects: []
  not_run:
    - "The package and its tests were not executed (read-only review); the assessment of the UI part rests on the dependency list, exported functions, man pages and vignettes at the pinned commit."
    - "The rendered pkgdown site under docs/ was not re-rendered or served; only the repository content at the pinned commit was inspected."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: deprot
> Part: ui
> Components, each to be cloned at the given version:
> - DEprot: https://github.com/sebastian-gregoricchio/DEprot at aadef39325590ac0bb627adf658de331054ec857
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin (skill directory `<repository>/skills/qpda-review`).

# Method

- Components cloned: DEprot at aadef39325590ac0bb627adf658de331054ec857
- Commands run, verbatim, with their exit status:
  - `git init -q src/DEprot && git -C src/DEprot fetch -q --depth 1 https://github.com/sebastian-gregoricchio/DEprot aadef39325590ac0bb627adf658de331054ec857 && git -C src/DEprot checkout -q --detach FETCH_HEAD && git -C src/DEprot rev-parse HEAD` — exit 0
  - `ls -la`, `find`, `grep -rn`, `nl -ba`, `cat`, `date +%Y-%m-%d`, `pi --version`, `env | grep -i "^PI_"` — exit 0 (read-only inspection)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

DEprot is an R package for imputation, normalisation and differential expression on LFQ proteomics data, used entirely from the R console or scripts; it provides no graphical interface, no web application and no interactive result exploration. A search of the repository at the pinned commit found no GUI or web framework in the dependencies, no GUI or browser/viewer entry point in the exported functions, and no documentation mentioning an interface. The single UI criterion is therefore "not claimed" and all three feature rows are "not found".

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| UI-REP-EXPORT | not claimed | The tool offers no interface in this part, so there are no interface settings to record. See 1. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| graphical configuration | not found | |
| web application | not found | |
| interactive result exploration | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| none | |

# Details

## 1. UI-REP-EXPORT: no interface is offered, so nothing to export

DEprot (version 3.0.0 at the pinned commit) describes itself as a "User-friendly wrapper for the analyses of LFQ-based proteomics" delivered as an R package; all functionality is reached through exported R functions called from the console or a script ([DESCRIPTION, title and description](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/DESCRIPTION#L1-L14)). The documentation section of the README lists only a web-manual of function reference pages and script-based vignettes (quick start, overview, time-course); no interface is documented ([README, Documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/README.md#L111-L119)).

I searched the dependency lists and the whole R source tree: the `Imports` and `Suggests` lists contain no GUI or web framework (no shiny, plotly, htmlwidgets, DT, flexdashboard, browser/viewer package) ([DESCRIPTION, Imports](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/DESCRIPTION#L18-L70), [DESCRIPTION, Suggests](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/DESCRIPTION#L71-L95)), and greps for `shiny`, `runApp`, `viewer`, `browseURL`, `httpgd`, `flexdashboard`, `interactive` and GUI-related terms over `R/`, `man/`, `vignettes/` and the README return nothing that offers a graphical or web interface. The only interactive behaviour found is a console prompt offering to install a missing optional package when `import.external()` is called with the default `install.missing = "ask"` in an interactive R session ([import.external.R, documented behaviour](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L45-L59)); this is a dependency-installation prompt, not a configuration or result-exploration interface.

Consequently the tool does not claim the UI part: settings are R function arguments, output exploration happens through static ggplot2-based plotting functions and a self-contained static HTML report (`export.report()`), and results are accessed programmatically (`get.results()`). There is no interface for which settings could be recorded and rerun without the interface, so UI-REP-EXPORT is "not claimed".

- [DESCRIPTION, Imports (no GUI/web framework)](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/DESCRIPTION#L18-L70)
- [DESCRIPTION, Suggests (no GUI/web framework)](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/DESCRIPTION#L71-L95)
- [README, Documentation (script-based usage only)](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/README.md#L111-L119)
- [import.external.R, the only interactive prompt found (package-install prompt)](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L45-L59)

# Defects noticed

- none

# Not run

- The package and its tests were not executed (read-only review); the assessment of the UI part rests on the dependency list, exported functions, man pages and vignettes at the pinned commit.
- The rendered pkgdown site under `docs/` was not re-rendered or served; only the repository content at the pinned commit was inspected.