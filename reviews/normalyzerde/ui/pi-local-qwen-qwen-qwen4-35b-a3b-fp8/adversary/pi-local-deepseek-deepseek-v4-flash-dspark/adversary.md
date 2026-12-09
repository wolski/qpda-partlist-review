---
title: "normalyzerde — UI: adversary review"
author: "Wolski (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: normalyzerde
  part: ui
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: UI-REP-EXPORT
      outcome: "confirmed"
      reason: "The component at the pinned commit contains no interface code (no shiny/golem/app.R/server.R, no web/GUI dependency in DESCRIPTION), and the README's online server is documented but its code is not in the repository, so 'not claimed' is supported. See 1."
  feature_checks: []
  not_run:
    - "The code of the online server at https://quantitativeproteomics.org/normalyzerde (and https://normalyzerde.serve.scilifelab.se) is not in the provided component and was not cloned, so whether that interface records its settings or is rerunnable without the interface could not be checked."
    - "Nothing of NormalyzerDE was installed or executed; no report output was generated, so the static-PDF/PNG character of the reports is assessed from the plotting code and documentation only."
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

# Method

- Components cloned: NormalyzerDE at 172959e0bd190b656dd78f94e7cf3799df61f06d (HEAD resolved to 172959e0bd190b656dd78f94e7cf3799df61f06d).
- Session read: the reviewer ran `git init`/`fetch`/`checkout`/`rev-parse` for the component; `ls` of the repo and of `R/ inst/ vignettes/ man/ tests/`; `grep` for web/GUI frameworks (shiny, react, angular, vue, dash, flask, django, plotly, htmlwidget, javascript, d3., bokeh, golem) across `R/`, `DESCRIPTION`, `vignettes/`, `README.md`; `grep` for server/web/online/gui/interactive/browser; `grep` for html/report in `R/*.R`; `nl -ba` of `DESCRIPTION`, `README.md`, `R/NormalyzerDE.R`, `R/generatePlots.R`, `R/calculateStatistics.R`; full reads of `vignettes/vignette.Rmd` and `README.md`; `grep -l` of shiny/golem/www/app.R/server.R; and `date +%F`. The report was written with a `write` tool call and then YAML-validated.
- Prompt check: passed, quoted from `input/prompt_check.txt`: "passed: the session's first user message equals the rendered prompt".

# Headline

The single verdict (UI-REP-EXPORT, "not claimed") is confirmed: the reviewed component contains no interface code and the only UI the README points to is an external server whose code is not in the provided component. The report lists no feature with status "found" and proposes no new feature, so there is nothing to refute on the feature side. No false feature claims were found.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| UI-REP-EXPORT | not claimed | confirmed | The component at the pinned commit contains no interface code and no web/GUI dependency; the README documents an online server but its code is not in the repository, so the criterion is not claimed within this part. See 1. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| (none) | — | The report has no feature with status "found" and no entries in `new_features`, so there are no feature claims to check per the skill (entries "not found" and "unclear" are not checked). |

# Details

## 1. UI-REP-EXPORT: settings recorded from the interface and rerunnable without it

The report's verdict is "not claimed", on the grounds that the reviewed component has no interface whose settings could be recorded or rerun, and that the online server named in the README lives in a separate codebase. I checked this against the pinned commit.

The repository contains no interface. The exported entry points are R functions: `normalyzer` and `normalyzerDE`, both in `R/NormalyzerDE.R` (the `normalyzer` definition cited at lines 86-113, and `normalyzerDE` at line 268), invoked from an R session or via `Rscript` (README "Executing from command line", lines 63-70). A repository-wide search found no Shiny/Golem application, no `app.R`/`server.R`/`ui.R`, and no HTML-widget or web framework.

- [R/NormalyzerDE.R#L86-L113](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L86-L113)
- [DESCRIPTION#L16-L36](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/DESCRIPTION#L16-L36)

The `Imports`/`Suggests` list (DESCRIPTION lines 16-36) contains vsn, preprocessCore, limma, MASS, ape, car, ggplot2, methods, utils, stats, SummarizedExperiment, matrixStats, ggforce, and (Suggests) knitr, testthat, rmarkdown, roxygen2, hexbin, BiocStyle — no web or GUI dependency. My grep for web/GUI frameworks across `R/`, `DESCRIPTION`, `vignettes/` and `README.md` returned only two unrelated "dash" matches (a contrast-string error message in `R/NormalyzerStatistics.R` and vignette text), exactly as the report states.

The only interface the tool claims is the online server named in the README:

- [README.md#L15-L21](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L15-L21)

Lines 15-21 document two URLs for an online server running NormalyzerDE, but no server source is present anywhere in the repository (no `inst/app`, `www/`, or Shiny module). Because the interface code is not part of the provided component, the report cannot document whether that interface records its settings with the results or whether a run could be rerun without it. Within the reviewed component the criterion is therefore not claimed, which supports the report's verdict.

The `vignettes/vignette.Rmd` documents only scripted use (`normalyzer`, `normalyzerDE`, and the stepwise functions), consistent with the report. Every evidence link the report cites was opened by the reviewer during the session (DESCRIPTION, README.md, R/NormalyzerDE.R, and vignette.Rmd), so no verdict is disputed for lack of inspection.

# Not run

- The code of the online server at https://quantitativeproteomics.org/normalyzerde (and https://normalyzerde.serve.scilifelab.se) is not in the provided component and was not cloned, so whether that interface records its settings or is rerunnable without the interface could not be checked.
- Nothing of NormalyzerDE was installed or executed; no report output was generated, so the static-PDF/PNG character of the reports is assessed from the plotting code and documentation only.
