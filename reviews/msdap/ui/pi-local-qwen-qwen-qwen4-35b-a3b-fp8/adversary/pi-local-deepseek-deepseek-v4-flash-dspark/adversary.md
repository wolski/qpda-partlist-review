---
title: "msdap — UI: adversary review"
author: "Wolski (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-08
qpda:
  schema: 1
  kind: adversary
  tool: msdap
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
      reason: "MS-DAP at this commit has no interface for choosing analysis settings (no Shiny/GUI/web app anywhere in R/, inst/, DESCRIPTION or NAMESPACE); configuration is R function arguments, so 'not claimed' is right. See 1."
  feature_checks:
    - label: browser-delivered RStudio environment via Docker container
      outcome: "confirmed"
      reason: "docker/msdap_launcher_unix.sh L68-L83 launches the container and opens RStudio Server at http://localhost:3839, and doc/docker.md L206-L211 documents it; not covered by any existing UI row. See 2."
  not_run:
    - "The tool was not installed or executed, and the Docker image was not built or started (skill rule); the RStudio environment was assessed from the launcher scripts, Dockerfile and documentation only."
    - "Whether the launcher script's browser-opening and container-run behaviour works as written was not verified at runtime."
    - "External assets outside this repository (e.g. a hosted MS-DAP web app, GitHub release launcher, shinyapps instance) were not checked; the repo was cloned at the pinned commit."
    - "The Excel-template workflow was not exercised in Excel/LibreOffice; only the R code that writes/reads the template was read."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: msdap
> Part: ui
> Components, each to be cloned at the given version:
> - msdap: https://github.com/ftwkoopmans/msdap at 8af39053b3b0df82601ee63d75eda275b7cedf6a
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: msdap at 8af39053b3b0df82601ee63d75eda275b7cedf6a (git rev-parse HEAD confirmed)
- Session read: I parsed input/session.jsonl. The reviewer's session read the qpda-review SKILL.md, references/partlist.yaml, references/report-template.md, references/features.md, references/criteria.md; cloned msdap; read README.md, R/quickstart.R, R/sample_metadata.R, R/export_data_tables.R, R/report_as_rmarkdown.R, doc/intro.md, doc/userguide.md, doc/docker.md, inst/rmd/report.Rmd, docker/Dockerfile, docker/msdap_launcher_unix.sh; ran rg/grep searches for shiny, gui, shinyapps, plotly, ggvis, reactive, dashboard, web app, interactive across R/, inst/, DESCRIPTION, NAMESPACE; checked NAMESPACE (274 lines, 103 exports). It did not run or install the tool; YAML validation was via ruby/python, not the tool's code.
- Prompt check: passed (quoted from input/prompt_check.txt: "passed: the session's first user message equals the rendered prompt")

# Headline

1 verdict confirmed (UI-REP-EXPORT "not claimed"), 1 new feature confirmed, no false feature claims. The report correctly found that MS-DAP offers no interface for choosing analysis settings, and its proposed new feature (browser-delivered RStudio environment via Docker) is real and documented at the pinned commit.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| UI-REP-EXPORT | not claimed | confirmed | MS-DAP at this commit has no interface for choosing analysis settings; no Shiny/GUI/web app exists and configuration is R function arguments. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| browser-delivered RStudio environment via Docker container | confirmed | The launcher script and Docker docs confirm the container opens RStudio Server at http://localhost:3839; not a duplicate of an existing UI row. |

# Details

## 1. UI-REP-EXPORT: settings chosen in the interface

I verified the report's central claim: MS-DAP at this commit offers no interface for choosing analysis settings.

- Searches for `shiny`, `gui`, `shinyapps`, `plotly`, `ggvis`, `reactive`, `dashboard`, `browseURL`, `viewer`, `web app` across `R/`, `inst/`, `DESCRIPTION` and `NAMESPACE` returned no real matches — only "GUI front-ends" in a comment in `R/util_generic.R` and ggplot `guide_legend` hits.
- `DESCRIPTION` and `NAMESPACE` have no `shiny`/`web`/`server`/`app` entries; `NAMESPACE` is 274 lines and exports only R functions (`grep -n "export"` shows only `export(...)` lines).
- The configuration surface is `analysis_quickstart()`'s named arguments (`R/quickstart.R` L78-L135), not a GUI; `README.md` L92-L135 demonstrates the all-code workflow.
- The only non-code configuration surface is the Excel template for sample metadata (`write_template_for_sample_metadata()` / `import_sample_metadata()`, `R/sample_metadata.R` L8-L20 and L61-L140; `doc/userguide.md` L114-L147; `README.md` L96-L102 "edit this template file in Excel or LibreOffice"), which covers experimental-design metadata (sample_id, shortname, group, exclude, extra columns) and not analysis settings such as filters, normalisation or DEA.
- Because there is no interface in which analysis settings are chosen, the UI-REP-EXPORT premise does not apply and "not claimed" is the right verdict. The report's supporting evidence is accurate and was read by the reviewer: `inst/rmd/report.Rmd` L660-L692 embeds the R command history ("automatically documenting the parameters/settings used") and L697-L704 embeds the session info; `R/quickstart.R` L259-L269 writes `dataset$samples` to an xlsx and saves `dataset.RData`.

One nuance: the reviewer cited `NAMESPACE#L1-L62` but the session inspected `NAMESPACE` via grep (export lines, line count, and a shiny/web search) rather than an `nl` read of L1-L62. The claim it supports (exports only R functions, no UI entry points) is verifiably true, so I do not treat this as an unopened citation.

- [R/quickstart.R — analysis_quickstart parameters](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/quickstart.R#L78-L135)
- [R/sample_metadata.R — write_template_for_sample_metadata()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/sample_metadata.R#L61-L140)
- [inst/rmd/report.Rmd — R command history and session info](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/inst/rmd/report.Rmd#L660-L704)
- [R/quickstart.R — dataset$samples and dataset.RData written](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/quickstart.R#L259-L269)
- [NAMESPACE — exported functions, no UI entry points](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/NAMESPACE)

## 2. browser-delivered RStudio environment via Docker container

The new feature is real and documented at the pinned commit.

- `docker/msdap_launcher_unix.sh` L68-L83: `URL_RSTUDIO="http://localhost:3839"` (L69), opens the browser to it (L73), and runs `docker run -p 3839:8787 ... ftwkoopmans/msdap:"$VERSION"` (L83).
- `docker/msdap_launcher_windows.ps1` likewise sets `$url_rstudio = "http://localhost:3839"` (L106) and `docker run -p 3839:8787 ...` (L121).
- `doc/docker.md` L206-L211 documents "Open a browser ... access MS-DAP at http://localhost:3839. You will be presented with a complete RStudio environment that contains MS-DAP!"
- The label is neutral and descriptive. No existing UI row (graphical configuration, web application, interactive result exploration) covers a browser-delivered RStudio IDE, so it is not a duplicate of "web application": the report correctly distinguishes the third-party RStudio Server from an MS-DAP web application.

- [docker/msdap_launcher_unix.sh — launch and open RStudio](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/docker/msdap_launcher_unix.sh#L68-L83)
- [doc/docker.md — RStudio environment at localhost:3839](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/docker.md#L206-L211)

The two defects the report noticed are accurate but are not checked outcomes and neither affects the verdict: `doc/docker.md` L198/L206-207 pin image `1.0.3` while `docker/Dockerfile` L36-37 installs `msdap_1.2.3.tar.gz` and `docker/msdap_launcher_unix.sh` L6 pins `VERSION="1.2.3"`; and `docker/msdap_launcher_unix.sh` L48 has spaces around `=` in `MSDAP_IMAGE_LOCAL = $(docker images -q ...)`, which is not a valid shell assignment.

# Not run

- The tool was not installed or executed, and the Docker image was not built or started (skill rule); the RStudio environment was assessed from the launcher scripts, Dockerfile and documentation only.
- Whether the launcher script's browser-opening and container-run behaviour works as written was not verified at runtime.
- External assets outside this repository (e.g. a hosted MS-DAP web app, GitHub release launcher, shinyapps instance) were not checked; the repo was cloned at the pinned commit.
- The Excel-template workflow was not exercised in Excel/LibreOffice; only the R code that writes/reads the template was read.
