---
title: "prolfqua — UI: AI-assisted part review"
author: "unattended QPDA run (AI-assisted, pi (version not recorded) / Qwen/Qwen4-35B-A3B-FP8)"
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
  harness: pi (version not recorded)
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: UI-REP-EXPORT
      verdict: "not claimed"
      reason: "Neither component offers an interface in which settings are chosen: configuration is a CLI/YAML workflow, and the interactive part (HTML reports with plotly/DT widgets) has no settings. See 1."
  features:
    - label: graphical configuration
      status: "not found"
    - label: web application
      status: "not found"
    - label: interactive result exploration
      status: "found"
      implementation: "prolfquapp: interactive plotly widgets (plotly_ggplot_subplot) and a crosstalk-linked, filterable DT::datatable of results embedded in the generated HTML reports (report templates Grp2Analysis_V2_R6.qmd, Grp2Analysis_V2_SE_tabset.qmd, QCandSSE_tabset.qmd, rendered by render_dea_reports); prolfqua: volcano_plotly(), ContrastsPlotter$volcano_plotly()/ma_plotly(), LFQDataPlotter$pca_plotly()"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/report_plotly_helpers.R#L27-L74 ; https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_R6.qmd#L460-L484 ; https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/utilities.R#L380-L452"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_R6.qmd#L462 ; https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/volcano_plotly.Rd#L57-L60"
  new_features: []
  defects: []
  not_run:
    - "The rendered HTML reports were not opened or verified to contain working widgets; rendering requires running quarto/prolfquapp, which this review does not do. The widget code and report templates were read instead."
    - "The external exploreDE Shiny application referenced by the report captions and inst/application scripts was not reviewed; it is a separate tool outside the two given components."
    - "Tests were read, not run; no installation of prolfqua, prolfquapp or their dependencies was performed."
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

qpda-review, from local plugin at <repository>/skills/qpda-review.

# Method

- Components cloned: prolfqua at 2e5aca0ad442a849670ff4ea53c08882c1c2f038, prolfquapp at ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6
- Commands run, verbatim, with their exit status (all exit 0):
  - `git init -q src/prolfqua && git -C src/prolfqua fetch -q --depth 1 https://github.com/fgcz/prolfqua 2e5aca0ad442a849670ff4ea53c08882c1c2f038 && git -C src/prolfqua checkout -q --detach FETCH_HEAD && git -C src/prolfqua rev-parse HEAD`
  - `git init -q src/prolfquapp && git -C src/prolfquapp fetch -q --depth 1 https://github.com/prolfqua/prolfquapp ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6 && git -C src/prolfquapp checkout -q --detach FETCH_HEAD && git -C src/prolfquapp rev-parse HEAD`
  - `grep -rn -il "shiny" src/prolfqua src/prolfquapp`
  - `grep -rn -il "plotly\|htmlwidget\|interactive" src/prolfqua/R src/prolfquapp/R`
  - `grep -rn -il "plumber\|api\|rest" src/prolfquapp/DESCRIPTION src/prolfquapp/NAMESPACE`
  - `grep -rn -i "graphical\|wizard\|point-and-click\|point and click\|menu" src/prolfqua/README.Rmd src/prolfqua/vignettes src/prolfquapp/README.md src/prolfquapp/vignettes src/prolfqua/AGENTS.md src/prolfquapp/AGENTS.md`
  - `grep -rn -i "interactive" src/prolfqua/README.Rmd src/prolfqua/vignettes/*.Rmd src/prolfquapp/README.md src/prolfquapp/vignettes/*.qmd src/prolfqua/man src/prolfquapp/man`
  - `grep -rn "plotly_ggplot_subplot" src/prolfquapp`
  - `grep -rn "render_dea_reports" src/prolfquapp/R src/prolfquapp/man`
  - `nl -ba` / `sed -n` reads of: src/prolfquapp/R/quarto_report_helpers.R, src/prolfquapp/R/report_plotly_helpers.R, src/prolfquapp/vignettes/Grp2Analysis_V2_R6.qmd, src/prolfquapp/README.md, src/prolfqua/R/utilities.R, src/prolfqua/R/ContrastsPlotter.R, src/prolfqua/R/LFQDataPlotter.R, src/prolfqua/man/volcano_plotly.Rd, src/prolfqua/tests/testthat/test-ContrastsPlotter.R, src/prolfquapp/tests/testthat/test-report_plotly_helpers.R
  - `grep -rn "volcano_plotly\|plotly\|crosstalk" src/prolfqua/tests src/prolfquapp/tests -l`
  - `cat src/prolfqua/DESCRIPTION src/prolfquapp/DESCRIPTION`
  - `ls` of the package roots, R/, vignettes/, inst/ directories of both components
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

prolfqua and prolfquapp offer no graphical or web interface for configuring or running an analysis: the tool chain is a command-line interface (shell scripts driving R and a YAML configuration) that emits static HTML reports. The interactive element is confined to result exploration: the generated HTML reports embed plotly widgets and a crosstalk-linked, filterable results table, and the prolfqua package exposes plotly plotting functions with crosstalk brushing. The single UI criterion (settings chosen in an interface recorded with the results) is therefore "not claimed": there is no settings interface in this part.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| UI-REP-EXPORT | not claimed | No interface exists in which settings are chosen; configuration is CLI/YAML, and the interactive reports carry no settings. See 1. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| graphical configuration | not found | |
| web application | not found | |
| interactive result exploration | found | [plotly_ggplot_subplot + DT table in report templates](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_R6.qmd#L460-L484), [volcano_plotly](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/utilities.R#L380-L452), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/volcano_plotly.Rd#L57-L60) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| (none) | |

# Details

## 1. UI-REP-EXPORT: settings chosen in an interface, recorded and rerunnable

The criterion asks whether settings chosen in an interface are recorded with the results and can be rerun without the interface. Neither component offers such an interface, so the criterion concerns a capability the tool does not offer within this part.

What was searched: a case-insensitive search for "shiny" across both cloned repositories finds only incidental matches — a citation key in a bibliography, a link to the unrelated POMAShiny tool in the prolfquapp README, an external exploreDE URL in `inst/application/bin/copy2Ustore.sh`, and an `exportShiny/*/` line in a `.gitignore`. Neither DESCRIPTION lists shiny, plumber or any other server-side framework in Imports or Suggests (prolfquapp's Imports include optparse, yaml and quarto-facing tooling; prolfqua's are plain analysis packages). A search for "graphical", "wizard", "menu" and similar terms in the READMEs, vignettes and agent docs finds nothing describing a configuration GUI.

The documented interaction model is a command-line workflow: prolfquapp is described in its README as "a command-line interface to the prolfqua R package", driven by copied shell scripts (`prolfqua_dataset.sh`, `prolfqua_yaml.sh`, `prolfqua_dea.sh`, ...), with analysis parameters written into a YAML file that the user edits by hand ("Edit the generated YAML file to set any additional parameters not exposed via the command line"). The only interactive artefacts are the generated HTML reports: quarto report templates rendered by `render_dea_reports()` embed plotly widgets (`plotly_ggplot_subplot`) and a crosstalk-linked `DT::datatable` of results. These reports are outputs for browsing; no settings are chosen in them (the thresholds shown are passed in as render parameters from the CLI configuration, `quarto_report_helpers.R` L79-L98). Since no settings are ever chosen in an interface, there is nothing for the criterion to record.

- [prolfquapp README: command-line interface description](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L3-L9)
- [prolfquapp README: YAML configuration step](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L96-L106)
- [prolfquapp DESCRIPTION: no server-side framework in Imports/Suggests](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/DESCRIPTION#L27-L88)
- [prolfqua DESCRIPTION: no server-side framework in Imports/Suggests](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/DESCRIPTION#L48-L99)

## Feature evidence: interactive result exploration

prolfquapp. The HTML reports generated from a DEA run are rendered from the quarto templates in `vignettes/` (`.render_quarto_doc_report`, `render_dea_reports`). The templates embed interactive widgets:

- `plotly_ggplot_subplot()` (exported from `R/report_plotly_helpers.R`) converts ggplots to plotly widgets, links legend clicks across panels and adds hover highlighting keyed by crosstalk groups. It is used inside the report templates themselves, e.g. the density-plot subplot in `Grp2Analysis_V2_R6.qmd` (L295-L303).
- The results table in `Grp2Analysis_V2_R6.qmd` (L460-L484) is an interactive, filterable `DT::datatable` whose caption documents it as such; it publishes a `crosstalk::SharedData` object in group "contrast_plots" so brushing links it to the plotly plots.
- Tests confirm the widget behaviour: `test-report_plotly_helpers.R` asserts legend de-duplication and hover highlighting; `test-quarto-se-report.R` exercises the report render with DT and plotly installed.

prolfqua. The package exports `volcano_plotly()` (`R/utilities.R`, exported in NAMESPACE L145), which builds one plotly volcano per contrast linked through crosstalk, and the plotter classes expose interactive variants: `ContrastsPlotter$volcano_plotly()` and `$ma_plotly()` (plotly with `highlight_key` crosstalk on the feature id) and `LFQDataPlotter$pca_plotly()`. `test-ContrastsPlotter.R` asserts that the plotly objects are of class plotly and that the volcano publishes into the same crosstalk group ("contrast_plots") that the report's DT table uses, so brushing the volcano highlights table rows and vice versa.

Notable boundary: the report's volcano figure itself is deliberately static — the template comment states that an interactive volcano would embed every feature and contrast into the HTML and make peptide-level reports too large — and the caption points users to the external exploreDE tool for full interactive exploration. The interactive widgets that remain (density subplots, PCA, the filterable/linked results table) still constitute interactive result exploration within the delivered reports.

- [prolfquapp: plotly_ggplot_subplot implementation](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/report_plotly_helpers.R#L27-L74)
- [prolfquapp: interactive DT results table in report template](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_R6.qmd#L460-L484)
- [prolfquapp: plotly density subplot in report template](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_R6.qmd#L295-L303)
- [prolfquapp: report rendering pipeline](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/quarto_report_helpers.R#L172-L217)
- [prolfquapp: test of plotly subplot legend and hover behaviour](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-report_plotly_helpers.R#L1-L48)
- [prolfqua: volcano_plotly implementation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/utilities.R#L380-L452)
- [prolfqua: ContrastsPlotter interactive volcano/MA methods](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsPlotter.R#L205-L257)
- [prolfqua: LFQDataPlotter$pca_plotly](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataPlotter.R#L254-L263)
- [prolfqua: crosstalk-group regression test](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-ContrastsPlotter.R#L141-L163)
- [prolfqua: volcano_plotly man page](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/volcano_plotly.Rd#L54-L60)
- [prolfquapp: README pointing to rendered example reports](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L5)

## Feature evidence: graphical configuration and web application (not found)

No graphical configuration exists: neither package depends on or bundles a Shiny/golem/Plumber application; prolfqua's configuration classes (AnalysisConfiguration, ContrastConfiguration) are programmatic R6 classes, and prolfquapp's configuration is a YAML file edited by hand or produced by the `prolfqua_yaml.sh` CLI script. No web application exists: there is no server component in either repository; the HTML reports are static files, and the only web service referenced (fgcz-shiny.uzh.ch/exploreDE in `inst/application/bin/copy2Ustore.sh`) is an external, separate tool. Searches performed: `grep -rn -il "shiny"` over both repos (only bibliography, an unrelated POMAShiny link, one external URL, one .gitignore line); `grep -rn -i "graphical\|wizard\|menu"` over READMEs, vignettes and agent docs (no hits describing a configuration UI); DESCRIPTION Imports/Suggests of both packages (no server framework).

- [prolfquapp: copy2Ustore.sh external exploreDE URL (not a bundled app)](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/inst/application/bin/copy2Ustore.sh#L40)
- [prolfquapp README: POMAShiny is cited as related work, not offered](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L160)

# Defects noticed

- none

# Not run

- The rendered HTML reports were not opened or verified to contain working widgets; rendering requires running quarto/prolfquapp, which this review does not do. The widget code and report templates were read instead.
- The external exploreDE Shiny application referenced by the report captions and inst/application scripts was not reviewed; it is a separate tool outside the two given components.
- Tests were read, not run; no installation of prolfqua, prolfquapp or their dependencies was performed.