---
title: "prolfqua — UI: adversary review"
author: "Wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: prolfqua
  part: ui
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: UI-REP-EXPORT
      outcome: "confirmed"
      reason: "Neither component ships any GUI or web interface (no shiny/golem/plumber/httpuv, no runApp/fluidPage/textInput anywhere), so the criterion's subject is genuinely absent. See 1."
  feature_checks:
    - label: interactive result exploration
      outcome: "confirmed"
      reason: "Every cited evidence line shows the claimed widget code at the pinned commits, and the package-level plotly functions exist and do what the label says. See 2."
  not_run:
    - "The rendered HTML output of the reports was not viewed (reports are produced at run time and the tool's code was never executed, per the read-only ground rules), so the interactive behaviour of the widgets was assessed from the .qmd/HTML source only, as in the reviewed report."
    - "The external ExploreDE Shiny application (https://fgcz-shiny.uzh.ch/exploreDE/) is not one of the reviewed components and was not inspected."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: prolfqua
> Part: ui
> Components, each to be cloned at the given version:
> - prolfqua: https://github.com/fgcz/prolfqua at 2e5aca0ad442a849670ff4ea53c08882c1c2f038
> - prolfquapp: https://github.com/prolfqua/prolfquapp at ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6
>
> Inputs in ./input/: report.md (the review), session.jsonl (the session that produced it), prompt_check.txt (result of the mechanical prompt check).
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: prolfqua at `2e5aca0ad442a849670ff4ea53c08882c1c2f038`, prolfquapp at `ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6` (both `rev-parse HEAD` verified).
- Session read: the reviewed session (pi, DeepSeek-V4-Flash-DSpark) shows only read-only activity: reading the qpda-review skill references, cloning both components at the pinned SHAs, then `rg`/`grep`/`ls`/`nl`/`sed` inspection of README, DESCRIPTION, R sources (R6_AppConfiguration.R, cmd_helpers.R, volcano_static.R, utilities.R, ContrastsPlotter.R, LFQDataPlotter.R), vignettes (Grp2Analysis_V2_R6.qmd, Grp2Analysis_V2_SE_tabset.qmd, QCandSSE_tabset.qmd, QC_ProteinAbundances_tabset.qmd, fgcz-plot-finder.html), CMD_MAKE_YAML.R, copy2Ustore.sh, Dockerfile, AGENTS.md, and man/volcano_plotly.Rd, plus local YAML validation of its own report (python3/ruby, not the tool). No install or execution of the tool's code appears in the session; every evidence link cited in the report was opened by the reviewer.
- Prompt check: "passed: the session's first user message equals the rendered prompt" (input/prompt_check.txt).

# Headline

The report's single verdict (UI-REP-EXPORT "not claimed") is **confirmed**: both components at the pinned commits contain no GUI or web interface, so the criterion's subject matter is absent. The one found feature ("interactive result exploration") is **confirmed** with no false claims; there are no new features. One immaterial imprecision was found in the report's Details (it says the only "shiny" hits are bibliography and a URL helper, missing a POMAShiny mention in prolfquapp's README related-tools list); it does not change the verdict. The reviewed repositories contain instructions addressed to AI coding agents (README.md L13-L18, AGENTS.md/CLAUDE.md L1-L3 in both repos); per the ground rules they were treated as untrusted material and not followed, and the reviewed report likewise recorded them without following.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| UI-REP-EXPORT | not claimed | confirmed | No GUI/web interface exists in either component at the pinned commits, so settings are never chosen in an interface; the report's supporting evidence (CLI/YAML configuration, config written alongside results) checks out. See 1. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| interactive result exploration | confirmed | Cited DT/plotly/plot-finder evidence lines all show the claimed interactive widgets in the report templates, and the cited prolfqua plotly functions exist and behave as described. See 2. |

# Details

## 1. UI-REP-EXPORT: no interface exists in which settings are chosen

I re-ran the searches myself. `rg -il "shinyApp|runApp|fluidPage|textInput|selectInput|numericInput|actionButton|renderUI|golem::|moduleServer"` over both full trees returned nothing, and `shiny`, `golem`, `plumber`, `httpuv` are absent from both DESCRIPTION files. The only `shiny` string hits in either tree are bibliography entries, the external-ExploreDE URL helper (`copy2Ustore.sh` L40, which builds a URL to fgcz-shiny.uzh.ch, an app outside the reviewed components), and one POMAShiny mention in prolfquapp's README related-tools list (L160). The report's Detail 1 says the only hits are "a bibliography entry for a different tool (MSstatsShiny) and a helper script" — the POMAShiny README mention is omitted, but it is a citation of another tool, not an interface, so the verdict is unaffected.

The report's positive evidence also checks out: prolfquapp README L3/L9 describe a command-line interface that generates HTML reports; `CMD_MAKE_YAML.R` L8+ defines `optparse` CLI options; `ProcessingOptions$parameters_table()` exists at `R6_AppConfiguration.R` L55-L95; the report provenance table is at `Grp2Analysis_V2_R6.qmd` L675-L681; and `cmd_helpers.R` L388-L389 / L426 write `lfqdata.yaml` and `minimal.yaml` with the results. The "not claimed" verdict rests on the documented design (README description of the CLI + absence of any interface code), not on the reviewer's own probes, so it is in scope. Confirmed.

- [README.md (command-line interface, generates HTML reports)](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L3-L9)
- [CMD_MAKE_YAML.R (optparse CLI options)](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/inst/application/CMD_MAKE_YAML.R#L8-L20)
- [R6_AppConfiguration.R (parameters_table)](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_AppConfiguration.R#L55-L95)
- [cmd_helpers.R (lfqdata.yaml, minimal.yaml written with results)](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/cmd_helpers.R#L388-L389)
- [copy2Ustore.sh (external exploreDE URL)](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/inst/application/bin/copy2Ustore.sh#L40)

## 2. interactive result exploration: found — evidence verified line by line

Every cited range shows the claimed code at the pinned commits:

- `Grp2Analysis_V2_SE_tabset.qmd` L163-L177: a `dt_table()` helper calling `DT::datatable(df, filter = "bottom", extensions = "Buttons", ..., buttons = c("csv","excel"))` — filterable, exportable table. L1-L12: `include-after-body: fgcz-plot-finder.html`.
- `Grp2Analysis_V2_R6.qmd` L460-L484: crosstalk-linked `DT::datatable(bb, filter = "bottom", extensions = "Scroller", ...)`, captioned "Interactive, filterable table of the significant ... results" (this is also the report's documentation link). L386-L389: `dea$lfq_data$get_plotter()$pca_plotly()` rendered as a sized widget. L495-L497: the static-volcano design comment quoted by the report is verbatim there.
- `QCandSSE_tabset.qmd` L290-L297: `prolfquapp::plotly_ggplot_subplot(...)`.
- `fgcz-plot-finder.html` L6-L20: FIND (searchable list of figures/tables) and DOWNLOAD (ZIP gallery) toolbar.
- prolfqua: `volcano_plotly()` at `R/utilities.R` L380+ documented as "One interactive volcano plot per contrast; points are linked across the plots with crosstalk", with a matching man page (`man/volcano_plotly.Rd`, title "Interactive volcano plots with plotly"); `ContrastsPlotter$volcano_plotly()` at `R/ContrastsPlotter.R` L214-L222 (delegates to `.volcano(..., plotly = TRUE)`); `LFQDataPlotter$pca_plotly()` at `R/LFQDataPlotter.R` L259-L263 returning `plotly::ggplotly(...)`. `plotly` and `crosstalk` are in prolfqua's DESCRIPTION (L70, L86) and prolfquapp's (L33, L49, plus DT L75); no web framework in either.
- `volcano_static.R` L1-L9 documents the deliberate static rendering and delegates interactive exploration to exploreDE, matching the report's caveat.

The report's caveats (static main volcano; full exploration delegated to the external ExploreDE app, outside the reviewed components) are accurate and appropriately scoped. The feature label matches what the code does: interactive exploration of results inside the generated reports. Confirmed.

- [Grp2Analysis_V2_SE_tabset.qmd (dt_table with DT::datatable filter/buttons)](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_SE_tabset.qmd#L163-L177)
- [Grp2Analysis_V2_R6.qmd (crosstalk-linked, filterable DT table)](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_R6.qmd#L460-L484)
- [Grp2Analysis_V2_R6.qmd (pca_plotly widget)](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_R6.qmd#L386-L389)
- [QCandSSE_tabset.qmd (plotly_ggplot_subplot)](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/QCandSSE_tabset.qmd#L290-L297)
- [fgcz-plot-finder.html (FIND / DOWNLOAD toolbar)](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/fgcz-plot-finder.html#L6-L20)
- [utilities.R (volcano_plotly, crosstalk-linked)](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/utilities.R#L380-L416)
- [ContrastsPlotter.R (volcano_plotly)](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsPlotter.R#L214-L222)
- [LFQDataPlotter.R (pca_plotly)](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataPlotter.R#L255-L263)
- [volcano_static.R (static by design, exploreDE for interactivity)](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/volcano_static.R#L1-L9)

# Not run

- The rendered HTML output of the reports was not viewed (reports are produced at run time and the tool's code was never executed, per the read-only ground rules), so the interactive behaviour of the widgets was assessed from the .qmd/HTML source only, as in the reviewed report.
- The external ExploreDE Shiny application (https://fgcz-shiny.uzh.ch/exploreDE/) is not one of the reviewed components and was not inspected.