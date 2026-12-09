---
title: "proteinbatcher — UI: AI-assisted part review"
author: "qpda review pipeline (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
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
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: UI-REP-EXPORT
      verdict: "not claimed"
      reason: "The tool offers no graphical or web interface at all; all settings are R function arguments, so there is no interface settings export to assess. See 1."
  features:
    - label: graphical configuration
      status: "not found"
    - label: web application
      status: "not found"
    - label: interactive result exploration
      status: "not found"
  new_features: []
  defects:
    - summary: "The package title claims \"interactive visualization\", but the package contains no interactive code: no shiny/plotly/htmlwidgets dependency, and all plots are static ggplot2 figures written to PDF/PNG files."
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/DESCRIPTION#L2"
not_run:
  - "The upstream development repository named in DESCRIPTION (https://github.com/DataScienceRD-Almirall/ProteinBatcher) was not cloned; only the given bioc/ProteinBatcher component at the pinned commit was reviewed, per the prompt."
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

qpda-review, from local plugin (<repository>/skills/qpda-review), commit not recorded.

# Method

- Components cloned: ProteinBatcher at ffbf19397bf870f036fd6920889c236a320c6e35
- Commands run, verbatim, with their exit status:
  - `git init -q src/ProteinBatcher && git -C src/ProteinBatcher fetch -q --depth 1 https://github.com/bioc/ProteinBatcher ffbf19397bf870f036fd6920889c236a320c6e35 && git -C src/ProteinBatcher checkout -q --detach FETCH_HEAD` (0)
  - `git -C src/ProteinBatcher rev-parse HEAD` (0)
  - `find src/ProteinBatcher/R src/ProteinBatcher/inst src/ProteinBatcher/vignettes src/ProteinBatcher/tests src/ProteinBatcher/man -type f | sort` (0)
  - `rg -in "shiny|plotly|interactive|gui|web|app|widget|reactive" src/ProteinBatcher --glob '!inst/extdata' -l` (0)
  - `rg -in "shiny|plotly|widget|reactive" src/ProteinBatcher -l` and `rg -in "interactive" src/ProteinBatcher -g '!inst/extdata'` (0)
  - `cat -n src/ProteinBatcher/README.md src/ProteinBatcher/DESCRIPTION` (0)
  - `cat src/ProteinBatcher/NAMESPACE src/ProteinBatcher/.Rbuildignore; rg -in "html|report|browse|viewer|browser|export" ...` (0)
  - `nl -ba src/ProteinBatcher/R/Step4_Volcano.R | sed -n '1,120p'`, `nl -ba src/ProteinBatcher/man/ProteinBatcher-package.Rd`, `nl -ba src/ProteinBatcher/NEWS.md` (0)
  - `nl -ba src/ProteinBatcher/vignettes/Vignette.Rmd | sed -n '1,60p'`, `nl -ba src/ProteinBatcher/R/Step6_Wrapper_Workflow.R | sed -n '150,230p'` and `... '300,370p'` (0)
  - `nl -ba src/ProteinBatcher/R/Step5_Deregulogram.R | sed -n '130,167p'`, `nl -ba src/ProteinBatcher/R/Volcano_helpers.R | sed -n '95,111p'`, `nl -ba src/ProteinBatcher/R/Step4_Volcano.R | sed -n '170,210p'` (0)
  - `git -C src/ProteinBatcher log --oneline -1`, `git -C src/ProteinBatcher show --stat --oneline HEAD` (0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

ProteinBatcher at this commit is a plain R package: a programmatic pipeline (`run_proteomics_pipeline()`) with static ggplot2 volcano plots and deregulograms exported to PDF/PNG files. It offers no graphical configuration, no web application, and no interactive result exploration — every "UI" feature row is not found, and the sole UI criterion (export of interface settings) is not claimed. One documentation overstatement was noticed: the package title claims "interactive visualization" although no interactive component or dependency exists.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| UI-REP-EXPORT | not claimed | The tool offers no interface from which settings could be chosen; configuration is exclusively via R function arguments, so the criterion (interface settings recorded and rerunnable without the interface) does not apply. See 1. |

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

## 1. UI-REP-EXPORT: no interface exists, so no interface settings to export

I searched the whole component for any graphical or web interface. A case-insensitive search for `shiny`, `plotly`, `widget` and `reactive` over the entire repository returned only a data-file false positive (the gene name "AT-rich interactive domain"-containing proteins in `inst/extdata/2024MK017_..._pg_matrix.tsv`). The only hit for `interactive` in code and documentation is the package title's phrase "interactive visualization" ([DESCRIPTION#L2](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/DESCRIPTION#L2), [man/ProteinBatcher-package.Rd#L7](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/ProteinBatcher-package.Rd#L7)). The `inst/` directory contains only `extdata/` (input examples and example output figures), with no Shiny app or web assets. `NAMESPACE` imports no interactive-plotting library — only static plotting from ggplot2, grDevices and grid ([NAMESPACE#L1-L74](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/NAMESPACE#L1-L74)).

Configuration in this tool happens entirely through R function arguments: `run_proteomics_pipeline()` takes `tests`, `tests_interaction`, `formula`, `reference_condition`, `plots`, etc. as parameters ([R/Step6_Wrapper_Workflow.R#L163-L188](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L163-L188)). Result exploration is likewise programmatic: the pipeline returns a list of `SummarizedExperiment` objects for inspection in R ([R/Step6_Wrapper_Workflow.R#L361-L370](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L361-L370)), and the visualization functions write static PDF files as a side effect: the deregulogram is printed into `grDevices::pdf(...)` and closed with `dev.off()` ([R/Step5_Deregulogram.R#L159-L166](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step5_Deregulogram.R#L159-L166)), and volcano plots are exported the same way ([R/Step4_Volcano.R#L198-L206](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step4_Volcano.R#L198-L206)); `plot_volcano_customized()` returns a static ggplot object or a data frame, with no interactive backend ([R/Step4_Volcano.R#L94-L116](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step4_Volcano.R#L94-L116)).

Because the tool does not offer an interface in this part, the criterion — settings chosen in the interface being recorded with results and rerunnable without it — is not claimed. (For context only: the pipeline itself is code-driven, so rerunning without an interface is trivially the normal mode of use, and `NEWS.md` records that a former HTML dependency `htmltools` was removed as unused ([NEWS.md#L24-L25](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/NEWS.md#L24-L25)).)

# Defects noticed

- The package `Title` in [DESCRIPTION#L2](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/DESCRIPTION#L2) and the package help page title in [man/ProteinBatcher-package.Rd#L7](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/ProteinBatcher-package.Rd#L7) advertise "interactive visualization", but the checked-out code contains no interactive visualization: no interactive-plotting or web dependency in [DESCRIPTION#L23-L38](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/DESCRIPTION#L23-L38) or [NAMESPACE](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/NAMESPACE#L1-L74), and all figures are static PDF/PNG files written via `grDevices::pdf()` ([R/Step5_Deregulogram.R#L162-L164](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step5_Deregulogram.R#L162-L164)). This does not change any verdict.

# Not run

- The upstream development repository named in DESCRIPTION/README (https://github.com/DataScienceRD-Almirall/ProteinBatcher) was not cloned; only the component specified in the prompt (bioc/ProteinBatcher at ffbf19397bf870f036fd6920889c236a320c6e35) was reviewed. If that repository hosts a separate web/GUI front end, it was outside the scope given in the prompt.
- Nothing was installed or executed; all findings are from reading documentation, source and test files at the pinned commit.