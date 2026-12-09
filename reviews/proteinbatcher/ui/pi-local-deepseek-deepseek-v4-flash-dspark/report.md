---
title: "proteinbatcher — ui: AI-assisted part review"
author: "Wolski (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: proteinbatcher
  part: ui
  components:
    - name: ProteinBatcher
      repository: https://github.com/bioc/ProteinBatcher
      version: ffbf19397bf870f036fd6920889c236a320c6e35
      commit: ffbf19397bf870f036fd6920889c236a320c6e35
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: UI-REP-EXPORT
      verdict: "not claimed"
      reason: "No interface exists in this part; all settings are supplied as function arguments and no interface settings need recording or rerunning. See 1."
  features:
    - label: graphical configuration
      status: "not found"
    - label: web application
      status: "not found"
    - label: interactive result exploration
      status: "not found"
  new_features: []
  defects:
    - summary: "The package title claims 'interactive visualization', but the visualization entry points produce static PDF/PNG plots."
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/DESCRIPTION#L2"
  not_run:
    - "Nothing of the tool was installed or executed; behaviour was assessed from source and documentation only."
    - "No interactive behaviour could be exercised, because no interface is implemented."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: proteinbatcher
> Part: ui
> Components, each to be cloned at the given version:
> - ProteinBatcher: https://github.com/bioc/ProteinBatcher at ffbf19397bf870f036fd6920889c236a320c6e35
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from the local plugin at `<repository>/skills/qpda-review`.

# Method

- Components cloned: ProteinBatcher at `ffbf19397bf870f036fd6920889c236a320c6e35`.
- Commands run, verbatim, with their exit status:
  - `git init -q src/ProteinBatcher && git -C src/ProteinBatcher fetch -q --depth 1 https://github.com/bioc/ProteinBatcher ffbf19397bf870f036fd6920889c236a320c6e35 && git -C src/ProteinBatcher checkout -q --detach FETCH_HEAD && git -C src/ProteinBatcher rev-parse HEAD` → exit 0, printed `ffbf19397bf870f036fd6920889c236a320c6e35`.
  - `ls -la src/ProteinBatcher/` → exit 0.
  - `find src/ProteinBatcher/inst -type f` → exit 0.
  - `grep -rniE "shiny|interactive|plotly|htmlwidget|widget|browser|webapp|web app|gtk|tcltk|tk$|gwidget|dash|dashboard|html$|\.html|ui|gui|rstudio|addins|gadget|app\b|server\.R|ui\.R|flexdashboard|blo|jsonlite|leaflet" src/ProteinBatcher --include="*.R" --include="*.md" --include="*.Rmd" --include="*.Rd" --include="DESCRIPTION" --include="NAMESPACE"` → exit 0.
  - `grep -rniE "shiny|plotly|htmlwidget|htmlwidgets|leaflet|server\.R|ui\.R|fluidPage|runApp|flexdashboard|DT::|datatable|reactive|observe|input\$|output\$" src/ProteinBatcher` → exit 0 (no interface framework matches).
  - `nl -ba src/ProteinBatcher/DESCRIPTION | head -30` → exit 0.
  - `nl -ba src/ProteinBatcher/man/ProteinBatcher-package.Rd | head -20` → exit 0.
  - `nl -ba src/ProteinBatcher/R/Step4_Volcano.R | tail -40` → exit 0.
  - `nl -ba src/ProteinBatcher/R/Step5_Deregulogram.R | sed -n '150,200p'` → exit 0.
  - `nl -ba src/ProteinBatcher/NAMESPACE | sed -n '1,15p'` → exit 0.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

The `ui` part covers interactive use, graphical configuration and web access. ProteinBatcher exposes no interface at all: all analysis settings are passed as R function arguments to `run_proteomics_pipeline()` and the only "visualisation" is static PDF/PNG plots (volcano plots and deregulograms) written by `grDevices::pdf()`. Because no interface exists, the sole UI criterion (`UI-REP-EXPORT`) is `not claimed` and all three feature rows are `not found`.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| UI-REP-EXPORT | not claimed | No interface exists in this part; settings are supplied as function arguments and no interface settings need recording or rerunning. See 1. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| graphical configuration | not found | |
| web application | not found | |
| interactive result exploration | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |

# Details

## 1. UI-REP-EXPORT: no interface exists, so nothing to export/rerun

I searched every component for an interface: a web framework (Shiny, plotly, htmlwidgets, leaflet, `runApp`, `fluidPage`, a `server.R`/`ui.R`), any GUI toolkit, and any exported UI entry point. The exported API is entirely analysis-oriented: `filter_se_missing`, `impute_se`, `test_limma_customized`, `run_proteomics_pipeline`, `plot_volcano_customized`, `plot_deregulogram` and the internal `.pp_organize_effects` ([NAMESPACE](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/NAMESPACE#L3-L9)). No `shiny`, `plotly`, `htmlwidget`, `leaflet`, `runApp`, `fluidPage`, `reactive`, `observe`, `input$`/`output$` or GUI code appears anywhere in the repository.

Configuration of the analysis is done exclusively through the argument list of `run_proteomics_pipeline()` (`percent_missing`, `tests`, `tests_interaction`, `formula`, `reference_condition`, `paired`, `block_effect`, `plots`, ...) ([Step6_Wrapper_Workflow.R](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L274-L284)); there is no graphical configuration screen whose settings would need to be recorded and replayed. Consequently the criterion "settings chosen in the interface are recorded with the results and can be rerun without the interface" is not claimed.

The only "visualisation" is static: `plot_volcano_customized()` returns a ggplot2 object or, when driven by `.pp_export_volcano_tables()`, writes a `.pdf` file via `grDevices::pdf()` ([Step4_Volcano.R](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step4_Volcano.R#L198-L206)); `plot_deregulogram()` likewise writes a `.pdf` ([Step5_Deregulogram.R](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step5_Deregulogram.R#L159-L164)). These are not interactive and do not provide graphical configuration, a web application, or interactive result exploration.

- [NAMESPACE: exports are analysis functions only](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/NAMESPACE#L3-L9)
- [run_proteomics_pipeline(): all settings are function arguments](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L274-L284)
- [volcano export writes a static PDF](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step4_Volcano.R#L198-L206)
- [deregulogram writes a static PDF](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step5_Deregulogram.R#L159-L164)

# Defects noticed

- The package title advertises "interactive visualization" ([DESCRIPTION](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/DESCRIPTION#L2), mirrored in the package man page at [ProteinBatcher-package.Rd](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/ProteinBatcher-package.Rd#L7)), but the visualisation entry points produce static PDF/PNG plots written with `grDevices::pdf()`. The documentation and the implemented behaviour disagree.

# Not run

- Nothing of the tool was installed or executed; behaviour was assessed from source and documentation only.
- No interactive behaviour could be exercised, because no interface is implemented.
