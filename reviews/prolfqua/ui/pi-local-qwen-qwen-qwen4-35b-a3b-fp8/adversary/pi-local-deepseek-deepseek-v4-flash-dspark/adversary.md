---
title: "prolfqua — UI: adversary review"
author: "unattended QPDA run (AI-assisted, pi (version not recorded) / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: prolfqua
  part: ui
  reviewed_report:
    harness: pi (version not recorded)
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: pi (version not recorded)
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: UI-REP-EXPORT
      outcome: "confirmed"
      reason: "Neither component exposes an interface in which settings are chosen; configuration is CLI/YAML, the HTML reports carry no settings, and no Shiny/Plumber/Golem/app.R exists in either repository. See 1."
  feature_checks:
    - label: interactive result exploration
      outcome: "confirmed"
      reason: "plotly_ggplot_subplot, the crosstalk-linked DT::datatable and the plotly plotting functions all exist at the pinned commits, the cited lines show them, and the documentation describes them. See 2."
  not_run:
    - "The rendered HTML reports were not opened or verified to contain working widgets; rendering requires running quarto/prolfquapp, which this review does not do (consistent with the ground rule never to run the tool)."
    - "The external exploreDE Shiny application referenced by report captions and inst/application scripts was not reviewed; it is a separate tool outside the two given components."
    - "Tests were read, not run; no installation or execution of prolfqua, prolfquapp or their dependencies was performed."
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

# Method

- Components cloned: prolfqua at 2e5aca0ad442a849670ff4ea53c08882c1c2f038, prolfquapp at ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6 (both verified via `git rev-parse HEAD`).
- Session read: the session cloned both components at the pinned SHAs; ran repo-wide greps for `shiny`, `plotly`, `htmlwidget`, `interactive`, `plumber`, `api`, `rest`, `graphical`, `wizard`, `point-and-click`, `menu`; ran `cat`/`nl -ba`/`sed -n` reads of the READMEs, the two DESCRIPTION files, `R/report_plotly_helpers.R`, `R/quarto_report_helpers.R`, `R/R6_DEAReportGenerator.R`, the report templates in `vignettes/`, `R/utilities.R`, `R/ContrastsPlotter.R`, `R/LFQDataPlotter.R`, `man/volcano_plotly.Rd`, and the tests `test-ContrastsPlotter.R` and `test-report_plotly_helpers.R`; then wrote `report.md` and validated its YAML. It did not install or execute the tool (only git/grep/nl/sed/cat/ls and python3/ruby used to parse the review's own YAML).
- Prompt check: passed — "the session's first user message equals the rendered prompt".

# Headline

The single verdict (UI-REP-EXPORT = "not claimed") is confirmed: neither component offers an interface in which settings are chosen, and no Shiny/Plumber/Golem web application or GUI configuration exists in either repository at the pinned commits. The one "found" feature (interactive result exploration) is confirmed: the plotly widgets, crosstalk-linked DT table and the plotly plotting functions exist at the pinned versions, the cited lines show them, and the documentation describes them. No false feature claims. The two "not found" entries (graphical configuration, web application) were not checked per the discipline. The repositories contain `AGENTS.md`/`CLAUDE.md` contributor guidance addressed to AI agents (changelog and NAMESPACE generation); the review session did not follow any of it, and it contains nothing that attempts to bias a review.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| UI-REP-EXPORT | not claimed | confirmed | No interface with settings exists in either component; configuration is CLI/YAML, the reports carry no settings, and no server-side framework or app.R/ui.R/server.R is present. See 1. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| interactive result exploration | confirmed | The implementation, evidence and documentation all exist and match the label at the pinned commits. See 2. |

# Details

## 1. UI-REP-EXPORT: settings chosen in an interface, recorded and rerunnable

The criterion (statement in `references/criteria.md`: "Settings chosen in the interface are recorded with the results and can be rerun without the interface.") concerns a capability the part does not offer, and the report's "not claimed" verdict holds.

I tried to refute it. `prolfquapp/DESCRIPTION` Imports/Suggests (L27-L88) list analysis and report tooling (optparse, yaml, plotly, crosstalk, DT in Suggests) but no shiny, plumber or golem. `prolfqua/DESCRIPTION` (L48-L99) likewise lists no server-side framework. A repo-wide `grep -rn -il "shiny\|plumber\|golem"` over both trees returns only incidental matches: two `bibliography.bib` citation keys, a POMAShiny link in `prolfquapp/README.md` L160, an external exploreDE URL in `inst/application/bin/copy2Ustore.sh` L40, and an `exportShiny/*/` line in `inst/application/.gitignore`. `find` for `app.R`/`ui.R`/`server.R`/`golem*` returns nothing, and no `shiny|golem|plumber|rstudioapi` hit exists in either `R/` directory.

The documented interaction model is a command-line workflow: `prolfquapp/README.md` L3 calls the package "a command line interface to the prolfqua R Package" and L106 instructs the user to "Edit the generated YAML file to set any additional parameters not exposed via the command line." The `inst/application/bin/` directory holds only shell/batch scripts (prolfqua_dataset.sh, prolfqua_yaml.sh, prolfqua_dea.sh, etc.). The only interactive artefacts are the generated HTML reports, which are outputs for browsing: `render_quarto_se_report` passes `fdr_threshold`/`diff_threshold` as render parameters (`quarto_report_helpers.R` L79-L91), so the thresholds shown come from the CLI configuration, not from an interface. Since no settings are ever chosen in an interface, the criterion has nothing to record, and "not claimed" is the correct verdict.

- [prolfquapp README: command-line interface description](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L3-L9)
- [prolfquapp README: YAML configuration step](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L96-L106)
- [prolfquapp DESCRIPTION: no server-side framework in Imports/Suggests](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/DESCRIPTION#L27-L88)
- [prolfqua DESCRIPTION: no server-side framework in Imports/Suggests](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/DESCRIPTION#L48-L99)

## 2. interactive result exploration

The feature is present and matches the label. I checked each cited evidence line against the pinned commit.

prolfquapp. `plotly_ggplot_subplot` (exported from `R/report_plotly_helpers.R` L27-L74) converts ggplots with `plotly::ggplotly`, de-duplicates legends, sets `groupclick = "togglegroup"` and adds `plotly::highlight` hover fading keyed to crosstalk groups. It is used inside the report templates, e.g. the density subplot in `Grp2Analysis_V2_R6.qmd` L295-L303. The results table in `Grp2Analysis_V2_R6.qmd` L460-L484 is an interactive, filterable `DT::datatable` (`filter = "bottom"`, `extensions = "Scroller"`) built on a `crosstalk::SharedData` object in group `"contrast_plots"` (L472). The templates `Grp2Analysis_V2_SE_tabset.qmd` and `QCandSSE_tabset.qmd` also use `DT::datatable(filter = "bottom")` and `plotly_ggplot_subplot`. `render_dea_reports` (L172-L217) drives these templates through `.render_quarto_doc_report`, which sources the qmd from `vignettes/`.

prolfqua. `volcano_plotly()` (`R/utilities.R` L380-L452, exported at NAMESPACE L145) builds one plotly volcano per contrast and links them via `crosstalk::SharedData` with group `"contrast_plots"`. `ContrastsPlotter$volcano_plotly()`/`$ma_plotly()` (`R/ContrastsPlotter.R` L205-L257) call the private methods that use `plotly::highlight_key(~feature_id, group = self$crosstalk_group)` (L322, L339), and `LFQDataPlotter$pca_plotly()` (`R/LFQDataPlotter.R` L254-L263) returns a `plotly::ggplotly` PCA. Tests confirm the behaviour: `test-ContrastsPlotter.R` L141-L163 asserts the plotly volcano publishes into crosstalk group `"contrast_plots"` keyed on the feature ids, and `test-report_plotly_helpers.R` L1-L48 asserts legend de-duplication and hover fading. The documentation (`man/volcano_plotly.Rd` L54-L60) describes "One interactive volcano plot per contrast; points are linked across the plots with crosstalk".

The report's boundary note is accurate too: the report's own volcano figure is deliberately static (the template comment at `Grp2Analysis_V2_R6.qmd` L455 points users to the external exploreDE for full interactive exploration), but the density subplots, PCA and the filterable/crosstalk-linked results table still constitute interactive result exploration within the delivered reports. Nothing in the label or the feature row requires the full report to be interactive, so "found" stands.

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

# Not run

- The rendered HTML reports were not opened or verified to contain working widgets; rendering requires running quarto/prolfquapp, which the ground rule forbids. The widget code and report templates were read instead.
- The external exploreDE Shiny application referenced by report captions and `inst/application` scripts was not reviewed; it is a separate tool outside the two given components.
- Tests were read, not run; no installation or execution of prolfqua, prolfquapp or their dependencies was performed.
