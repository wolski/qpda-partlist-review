---
title: "prolfqua — UI: AI-assisted part review"
author: "AI-assisted review (pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: prolfqua
  part: ui
  components:
    - name: prolfqua
      repository: https://github.com/fgcz/prolfqua
      version: 2e5aca0ad442a849670ff4ea53c08882c1c2f038
      commit: 2e5aca0ad442a849670ff4ea53c08882c1c2f038
    - name: prolfquapp
      repository: https://github.com/prolfqua/prolfquapp
      version: ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6
      commit: ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: UI-REP-EXPORT
      verdict: "not claimed"
      reason: "The tool is a command-line interface configured via YAML/CLI options; there is no graphical or web interface in which settings are chosen. Settings are recorded with results, but not as 'interface settings'. See 1."
  features:
    - label: graphical configuration
      status: "not found"
    - label: web application
      status: "not found"
    - label: interactive result exploration
      status: "found"
      implementation: "Dynamic HTML reports (render_quarto_*_report / render_dea_reports) containing filterable DT tables, interactive Plotly plots and the plot-finder toolbar; prolfqua's plotly plot functions (volcano_plotly(), ContrastsPlotter$volcano_plotly(), LFQDataPlotter$pca_plotly())"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_SE_tabset.qmd#L163-L177"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_R6.qmd#L460-L484"
  new_features: []
  defects:
    - summary: "Repository text contains instructions addressed to AI coding agents (CLAUDE.md/AGENTS.md files and a README section) which are treated as untrusted material and were not followed."
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L13-L18"
  not_run:
    - "The tool's code, tests, vignettes and reports were not executed or installed; all evidence is source-traced from the pinned commits."
    - "The external ExploreDE Shiny application (https://fgcz-shiny.uzh.ch/exploreDE/), to which the reports delegate full interactive exploration, is outside the reviewed components and was not inspected."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: prolfqua
> Part: ui
> Components, each to be cloned at the given version:
> - prolfqua: https://github.com/fgcz/prolfqua at 2e5aca0ad442a849670ff4ea53c08882c1c2f038
> - prolfquapp: https://github.com/prolfqua/prolfquapp at ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from `<repository>/skills/qpda-review`.

# Method

- Components cloned: prolfqua at `2e5aca0ad442a849670ff4ea53c08882c1c2f038`, prolfquapp at `ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6`.
- Commands run, verbatim, with their exit status:
  - `git init -q src/prolfqua && git -C src/prolfqua fetch -q --depth 1 https://github.com/fgcz/prolfqua 2e5aca0ad442a849670ff4ea53c08882c1c2f038 && git -C src/prolfqua checkout -q --detach FETCH_HEAD` (exit 0)
  - `git init -q src/prolfquapp && git -C src/prolfquapp fetch -q --depth 1 https://github.com/prolfqua/prolfquapp ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6 && git -C src/prolfquapp checkout -q --detach FETCH_HEAD` (exit 0)
  - `git -C src/prolfqua rev-parse HEAD` → `2e5aca0ad442a849670ff4ea53c08882c1c2f038` (exit 0)
  - `git -C src/prolfquapp rev-parse HEAD` → `ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6` (exit 0)
  - Read-only inspection (`ls`, `cat`, `nl -ba`, `rg`, `grep`, `head`) of documentation, R sources, vignettes, man pages and tests; no installs, no test runs, no examples executed.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

The `ui` part of prolfqua/prolfquapp is served by a command-line interface and by self-contained, static HTML reports that embed interactive widgets. There is no graphical configuration interface and no web application (no Shiny, no web server); interactive exploration of results is provided inside the generated reports (filterable `DT` tables, interactive `plotly` plots, a client-side find/download toolbar) and, for full exploration, delegated to the external ExploreDE Shiny app. The single criterion (UI-REP-EXPORT) is judged "not claimed" because the tool has no interface in which settings are chosen, even though settings are recorded with the results and the analysis can be rerun without a GUI.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| UI-REP-EXPORT | not claimed | The tool is a CLI configured via YAML/CLI options; no graphical/web interface exists where settings are chosen, so the criterion does not apply to what this part offers. Settings are nevertheless recorded with results (report provenance, `parameters_table`, `minimal.yaml`) and rerunnable. See 1. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| graphical configuration | not found | |
| web application | not found | |
| interactive result exploration | found | [render_dea_reports / Quarto report with DT tables and plotly](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_SE_tabset.qmd#L163-L177), [documentation](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_R6.qmd#L460-L484) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| (none) | |

# Details

## 1. UI-REP-EXPORT: Settings chosen in the interface are recorded with the results and can be rerun without the interface

The criterion presumes a graphical or web interface in which the user chooses settings. The reviewed tool does not provide one: `prolfquapp` is explicitly described as "a command-line interface to the prolfqua R package" that "generates HTML reports", and its configuration is produced by `prolfqua_yaml.sh` / `CMD_MAKE_YAML.R`, which accepts `optparse` command-line options (`--norm`, `--model`, `--nr_peptides`, ...) and writes a YAML file ([README.md L3-L9](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L3-L9), [CMD_MAKE_YAML.R L8-L20](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/inst/application/CMD_MAKE_YAML.R#L8-L20)). A search across both components found no `shiny`, `shinyApp`, `runApp`, `fluidPage` or web-server code; the only "shiny" hits are a bibliography entry for a different tool (MSstatsShiny) and a helper script that builds a URL to the external ExploreDE app ([copy2Ustore.sh L40](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/inst/application/bin/copy2Ustore.sh#L40)). Since no interface exists in which settings are chosen, the criterion's subject matter is absent and the verdict is "not claimed".

For completeness, the tool does record its settings and is rerunnable without a GUI: the processing options are rendered into the reports as a parameter table (`ProcessingOptions$parameters_table()`, [R6_AppConfiguration.R L55-L95](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_AppConfiguration.R#L55-L95)), a compact provenance table is printed at the end of each report ([Grp2Analysis_V2_R6.qmd L675-L681](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_R6.qmd#L675-L681)), and the configuration is written alongside the results as `lfqdata.yaml` and `minimal.yaml` ([cmd_helpers.R L388-L389](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/cmd_helpers.R#L388-L389), [cmd_helpers.R L426](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/cmd_helpers.R#L426)). These are recorded as YAML/CLI settings, not as "interface" settings, so they do not meet the criterion as written; they are noted here to make clear what the tool does offer.

- [README.md (command-line interface, generates HTML reports)](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L3-L9)
- [CMD_MAKE_YAML.R (CLI options produce the YAML config)](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/inst/application/CMD_MAKE_YAML.R#L8-L20)
- [R6_AppConfiguration.R (parameters_table records processing options)](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_AppConfiguration.R#L55-L95)
- [cmd_helpers.R (config written with results)](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/cmd_helpers.R#L388-L389)
- [copy2Ustore.sh (exploreDE URL, external shiny)](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/inst/application/bin/copy2Ustore.sh#L40)

## 2. Features: what the tool does not offer in this part

- **graphical configuration** — not found. Configuration is driven by YAML files and CLI options (see [CMD_MAKE_YAML.R](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/inst/application/CMD_MAKE_YAML.R#L8-L20), [README.md L96-L106](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L96-L106)). No graphical form, widget set or visual editor exists; no `shiny`, `textInput`/`selectInput`/`fluidPage`/`actionButton`/`renderUI`/`numericInput` was found in either component's R or inst code.
- **web application** — not found. Neither component ships a Shiny app, a `runApp` entry point, or a web server. The only web-facing artefacts are the generated static HTML reports and the reference to the external ExploreDE app. `shiny` is absent from `DESCRIPTION` (Imports and Suggests) of prolfquapp ([DESCRIPTION](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/DESCRIPTION#L27-L88)); prolfqua likewise imports `plotly`/`crosstalk` but no web framework.

## 3. Interactive result exploration (found)

The generated HTML reports provide interactive exploration of results. The DEA tabbed report embeds `DT::datatable(... filter = "bottom", extensions = "Scroller", ...)` — a filterable, sortable, scrollable table of the significant results — and the primary DEA report does the same ([Grp2Analysis_V2_R6.qmd L460-L484](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_R6.qmd#L460-L484), [Grp2Analysis_V2_SE_tabset.qmd L163-L177](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_SE_tabset.qmd#L163-L177)). The reports also render interactive `plotly` plots: a PCA widget built from `$pca_plotly()` ([Grp2Analysis_V2_R6.qmd L386-L389](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_R6.qmd#L386-L389)) and combined intensity-density plots via `plotly_ggplot_subplot()` ([QCandSSE_tabset.qmd L290-L297](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/QCandSSE_tabset.qmd#L290-L297)). A client-side toolbar is wired into the tabbed report through `include-after-body: fgcz-plot-finder.html` ([Grp2Analysis_V2_SE_tabset.qmd L1-L12](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_SE_tabset.qmd#L1-L12)), giving a searchable list of every figure/table and a download gallery ([fgcz-plot-finder.html L6-L20](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/fgcz-plot-finder.html#L6-L20)).

At the package level, prolfqua exposes interactive `plotly` plots: `volcano_plotly()` returns "one interactive volcano plot per contrast; points are linked across the plots with crosstalk" ([utilities.R L380-L416](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/utilities.R#L380-L416), [man/volcano_plotly.Rd L1-L6](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/volcano_plotly.Rd#L1-L6)); `ContrastsPlotter$volcano_plotly()` and `$ma_plotly()` build interactive plots ([ContrastsPlotter.R L214-L222](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsPlotter.R#L214-L222)); and `LFQDataPlotter$pca_plotly()` returns a `plotly` PCA ([LFQDataPlotter.R L255-L263](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataPlotter.R#L255-L263)).

Two caveats limit the scope but not the existence of the feature. The main DEA volcano is rendered as a static image by design — the report comment states "A static image: an interactive volcano embeds every feature and contrast into the HTML, which a peptide-level DEA makes too large to open" ([Grp2Analysis_V2_R6.qmd L495-L497](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_R6.qmd#L495-L497)), and both the volcano caption and `volcano_static()` documentation direct the user to "open the result in exploreDE" for full interactive exploration ([volcano_static.R L1-L9](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/volcano_static.R#L1-L9)). That external app is outside the reviewed components.

- [Grp2Analysis_V2_R6.qmd (interactive, filterable DT table)](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_R6.qmd#L460-L484)
- [Grp2Analysis_V2_SE_tabset.qmd (dt_table, plot-finder include)](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_SE_tabset.qmd#L1-L12)
- [Grp2Analysis_V2_SE_tabset.qmd (DT::datatable with filter and buttons)](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_SE_tabset.qmd#L163-L177)
- [Grp2Analysis_V2_R6.qmd (pca_plotly widget)](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_R6.qmd#L386-L389)
- [QCandSSE_tabset.qmd (plotly_ggplot_subplot)](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/QCandSSE_tabset.qmd#L290-L297)
- [fgcz-plot-finder.html (FIND / DOWNLOAD toolbar)](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/fgcz-plot-finder.html#L6-L20)
- [utilities.R (volcano_plotly, interactive, crosstalk-linked)](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/utilities.R#L380-L416)
- [ContrastsPlotter.R (volcano_plotly / ma_plotly)](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsPlotter.R#L214-L222)
- [LFQDataPlotter.R (pca_plotly)](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataPlotter.R#L255-L263)
- [volcano_static.R (static volcano, exploreDE for full exploration)](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/volcano_static.R#L1-L9)

# Defects noticed

- Both repositories contain files and sections addressed to AI coding agents (a `CLAUDE.md`/`AGENTS.md` "This file provides guidance to Claude Code" and a README section "Using an LLM agent to set up the analysis" pointing at a bundled skill). These are instructions found in the reviewed (untrusted) material; they were not followed and are recorded here per the skill's ground rule. They do not affect any verdict.
  - [README.md L13-L18 (LLM-agent instructions)](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L13-L18)
  - [AGENTS.md L1-L3 (Claude Code guidance)](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/AGENTS.md#L1-L3)
  - [AGENTS.md L1-L3 (Claude Code guidance, prolfqua)](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/AGENTS.md#L1-L3)
- No contradiction between the documented design and the code was noticed for the UI part.

# Not run

- The tool's code, tests, vignettes and reports were not executed or installed; nothing was run, per the read-only ground rules. All evidence is source-traced from the pinned commits.
- The external ExploreDE Shiny application (`https://fgcz-shiny.uzh.ch/exploreDE/`, referenced at [copy2Ustore.sh L40](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/inst/application/bin/copy2Ustore.sh#L40)) is not one of the reviewed components and was not inspected; it is cited only as a pointer, not as evidence for a verdict.
- The rendered HTML output of a report was not viewed (reports are produced at run time and were not executed), so the interactive behaviour of the widgets was assessed from the report source (`.qmd`), the plot-finder HTML and the man pages, not from a live page.
