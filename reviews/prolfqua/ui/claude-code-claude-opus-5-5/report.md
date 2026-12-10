---
title: "prolfqua — UI: AI-assisted part review"
author: "witold (AI-assisted, claude-code unknown version / claude-opus-5-5)"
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
  harness: claude-code (version unknown)
  model: claude-opus-5-5
  skill: qpda-review
  verdicts:
    - criterion: UI-REP-EXPORT
      verdict: "not claimed"
      reason: "No interface for choosing analysis settings exists; settings come from CLI options and a YAML file, and the only interactive elements are read-only widgets in generated HTML reports. See 1."
  features:
    - label: graphical configuration
      status: "not found"
    - label: web application
      status: "not found"
    - label: interactive result exploration
      status: "found"
      implementation: "Generated DEA HTML report (prolfqua_dea.sh -> render_quarto_dea_report, Grp2Analysis_V2_R6.qmd) with interactive plotly density/PCA plots and a crosstalk-linked filterable DT results table; prolfqua functions volcano_plotly(), ContrastsPlotter$volcano_plotly(), ContrastsPlotter$ma_plotly(), LFQDataPlotter$pca_plotly()"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_R6.qmd#L464-L482"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/utilities.R#L380-L399"
  new_features: []
  defects: []
  not_run:
    - "ExploreDE (https://github.com/fgcz/exploreDE), the Shiny app that prolfquapp's README names as a downstream consumer of its SummarizedExperiment/AnnData output, is not one of the given components and was not reviewed."
    - "Rendered HTML reports were not generated or opened, because nothing of the tool is executed; interactivity is judged from the report source and the plotting code."
    - "The harness version could not be determined from inside the session."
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

qpda-review, from local plugin (`.qpda-plugin/skills/qpda-review`), commit unknown.

# Method

- Components cloned: prolfqua at 2e5aca0ad442a849670ff4ea53c08882c1c2f038, prolfquapp at ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6
- Commands run, verbatim, with their exit status (all exit 0):
  - `cat input/scope.json; ls .qpda-plugin/skills/qpda-review/references …/references/standards`
  - `grep -n -i -A40 "id: ui\|^## .*ui\b\|User interface" .qpda-plugin/skills/qpda-review/references/partlist.md`
  - `cat .qpda-plugin/skills/qpda-review/references/report-template.md`
  - `git init -q src/prolfqua && git -C src/prolfqua fetch -q --depth 1 https://github.com/fgcz/prolfqua 2e5aca0ad442a849670ff4ea53c08882c1c2f038 && git -C src/prolfqua checkout -q --detach FETCH_HEAD && git -C src/prolfqua rev-parse HEAD`
  - `git init -q src/prolfquapp && git -C src/prolfquapp fetch -q --depth 1 https://github.com/prolfqua/prolfquapp ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6 && git -C src/prolfquapp checkout -q --detach FETCH_HEAD && git -C src/prolfquapp rev-parse HEAD`
  - `grep -rIl -i "shiny\|plotly\|htmlwidget\|DT::\|crosstalk\|tcltk\|gWidgets" src --include=*.R --include=*.Rmd --include=*.md --include=DESCRIPTION --include=NAMESPACE --include=*.qmd --include=*.yml --include=*.yaml --include=*.py --include=*.sh`
  - `grep -rIn -i "shiny" src`
  - `grep -rIn -i "exploreDE\|interactive\|plotly\|GUI\|graphical\|web\b\|browser\|bfabric app\|dashboard" src/prolfquapp/README.md src/prolfquapp/DESCRIPTION src/prolfqua/README.md src/prolfqua/DESCRIPTION src/prolfquapp/inst/application/bin/copy2Ustore.sh`
  - `nl -ba src/prolfquapp/README.md`
  - `grep -rn -i "plotly\|DT::datatable\|crosstalk\|highlight_key" src/prolfqua/R src/prolfquapp/R src/prolfquapp/inst/templates src/prolfquapp/vignettes/Grp2Analysis_V2_R6.qmd`
  - `nl -ba src/prolfqua/R/utilities.R | sed -n 378,470p`
  - `nl -ba src/prolfquapp/vignettes/Grp2Analysis_V2_R6.qmd | sed -n …` (ranges 1-40, 76-100, 285-305, 380-392, 440-500, 565-580)
  - `grep -n -i "volcano\|ma_plotly\|interactive\|parameter\|yaml\|config" src/prolfquapp/vignettes/Grp2Analysis_V2_R6.qmd`
  - `nl -ba src/prolfquapp/inst/application/bin/copy2Ustore.sh; find src -name "fgcz-plot-finder.html"; ls src/prolfqua/man | grep -i plotly`
  - `grep -rn "Grp2Analysis_V2_R6\|fgcz-plot-finder" src/prolfquapp/R src/prolfquapp/inst --include=*.R --include=*.sh`
  - `nl -ba src/prolfquapp/R/quarto_report_helpers.R | sed -n …` (ranges 1-30, 85-100, 185-210)
  - `nl -ba src/prolfqua/R/ContrastsPlotter.R | sed -n 204,258p; nl -ba src/prolfqua/man/volcano_plotly.Rd | sed -n 1,12p; grep -n "plotly" src/prolfqua/tests/testthat/test-ContrastsPlotter.R`
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

prolfqua (R package) and prolfquapp (its command-line front end) have no graphical or web interface. The README describes prolfquapp as "a command-line interface", and analysis settings are set through shell-script options and a YAML file. The only interactive use is inside the static HTML reports the CLI generates: plotly plots and a crosstalk-linked, filterable DT table. prolfqua also exports plotly helpers (volcano, MA and PCA plots). Because no interface exists for choosing settings, the single criterion, UI-REP-EXPORT, is not claimed.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| UI-REP-EXPORT | not claimed | No interface for choosing analysis settings exists. Settings come from CLI options and a YAML file, and the only interactive elements are read-only widgets in generated HTML reports. See 1. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| graphical configuration | not found | |
| web application | not found | |
| interactive result exploration | found | [DEA HTML report: linked filterable DT table](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_R6.qmd#L464-L482), [volcano_plotly()](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/utilities.R#L416-L470), [ContrastsPlotter$volcano_plotly / ma_plotly](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsPlotter.R#L205-L257), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/utilities.R#L380-L399) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| none | |

# Details

## 1. UI-REP-EXPORT: no settings interface to record

The criterion asks whether settings chosen in an interface are recorded with the results and can be rerun without the interface.

**No settings interface.** The prolfquapp README calls the tool "a command-line interface to the prolfqua R package". Its workflow is five shell scripts (`prolfqua_dataset.sh`, `prolfqua_qc.sh`, `prolfqua_yaml.sh`, `prolfqua_contrasts.sh`, `prolfqua_dea.sh`). Parameters are set by command-line options and by editing a generated YAML file. A search of both repositories for `shiny` found no Shiny code, only a bibliography entry, a README "Related software" link and a deployment URL in a helper script. Neither repository contains any other GUI toolkit.

**What is interactive.** The interactive elements are plotly widgets and a crosstalk-linked `DT::datatable` inside the Quarto HTML report that `prolfqua_dea.sh` renders through `render_quarto_dea_report()`. They let the user hover, highlight, filter and sort results. They do not change any analysis setting.

**Why "not claimed".** No settings are chosen in an interface, so the criterion concerns a capability the tool does not offer within this part. For context: the report does list every processing parameter in `tbl-parameters`, built by `cfg$processing_options$parameters_table()`, but those parameters come from the CLI/YAML configuration.

- [README: prolfquapp is a command-line interface](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L9-L9)
- [README: YAML configuration step](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L96-L106)
- [README: DEA run via shell script](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L120-L131)
- [render_quarto_dea_report()](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/quarto_report_helpers.R#L94-L98)
- [Report parameter table](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_R6.qmd#L80-L94)

## 2. Feature: interactive result exploration (supporting evidence)

**prolfquapp report.** The DEA report embeds:
- an interactive density subplot (`plotly_ggplot_subplot`);
- an interactive PCA plot (`pca_plotly()`);
- a filterable, scrollable DT table of significant results, keyed by crosstalk group `contrast_plots`.

The report's volcano plot is static by design. Its comments give the HTML size of peptide-level DEAs as the reason, and the caption sends users to ExploreDE for interactive exploration.

**prolfqua functions.** prolfqua exports `volcano_plotly()` and the R6 methods `ContrastsPlotter$volcano_plotly()`, `ContrastsPlotter$ma_plotly()` and `LFQDataPlotter$pca_plotly()`. All are documented by roxygen. The tests (read, not run) assert that these return plotly objects and that volcano points share the crosstalk group with linked tables.

- [Report density subplot](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_R6.qmd#L288-L303)
- [Report PCA plotly](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_R6.qmd#L386-L389)
- [Static volcano, interactive exploration deferred to exploreDE](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_R6.qmd#L446-L456)
- [plotly_ggplot_subplot() with crosstalk highlight](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/report_plotly_helpers.R#L27-L73)
- [LFQDataPlotter$pca_plotly()](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataPlotter.R#L258-L261)
- [Tests: ContrastsPlotter plotly outputs](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-ContrastsPlotter.R#L37-L50)

## 3. Feature: web application and graphical configuration (not found)

**No web or GUI code in the components.** Neither repository contains a Shiny app, a web server or GUI code. The only link to a web app is `inst/application/bin/copy2Ustore.sh`, a site-specific helper script that does three things:
- copies a SummarizedExperiment `.rds` to a server over `scp`;
- prints an `https://fgcz-shiny.uzh.ch/exploreDE/?data=…` link;
- appends that link to `upload.txt`.

**ExploreDE is outside the review.** ExploreDE is a separate repository, not one of the given components, and was not reviewed. The README names it only as a downstream consumer of the exported files.

- [copy2Ustore.sh exploreDE URL](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/inst/application/bin/copy2Ustore.sh#L33-L46)
- [README: ExploreDE as downstream workflow](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L9-L9)

# Defects noticed

- none. For transparency: the prolfquapp README has a section aimed at LLM coding agents ([README.md#L13-L18](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L13-L18)) that tells them to use a bundled skill file. It is advice to users, not a defect. As repository content, it was read as material and not followed.

# Not run

- ExploreDE (https://github.com/fgcz/exploreDE), the Shiny app that prolfquapp's README names as a downstream consumer of its SummarizedExperiment/AnnData output, is not one of the given components and was not reviewed.
- Rendered HTML reports were not generated or opened, because nothing of the tool is executed; interactivity is judged from the report source and the plotting code.
- The harness version could not be determined from inside the session.
