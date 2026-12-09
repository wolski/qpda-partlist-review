---
title: "msdap — UI: AI-assisted part review"
author: "Wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-08
qpda:
  schema: 1
  kind: review
  tool: msdap
  part: ui
  components:
    - name: msdap
      repository: https://github.com/ftwkoopmans/msdap
      version: 8af39053b3b0df82601ee63d75eda275b7cedf6a
      commit: 8af39053b3b0df82601ee63d75eda275b7cedf6a
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: UI-REP-EXPORT
      verdict: "not claimed"
      reason: "MS-DAP offers no interface for choosing analysis settings; configuration lives in R code, which is rerunnable by design. See 1."
  features:
    - label: graphical configuration
      status: "unclear"
      implementation: "write_template_for_sample_metadata() / import_sample_metadata() (Excel-template workflow for sample metadata and group labels)"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/sample_metadata.R#L61-L140"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L114-L147"
      note: "The only graphical (spreadsheet-based) configuration surface is an Excel template for sample metadata, group labels and exclusion flags, edited in Excel/LibreOffice outside the tool; all analysis parameters (filters, normalization, DEA) are configured exclusively through R function arguments of analysis_quickstart(). Whether an external spreadsheet template qualifies as 'graphical configuration' is left to the maintainers."
    - label: web application
      status: "not found"
    - label: interactive result exploration
      status: "not found"
  new_features:
    - label: "browser-delivered RStudio environment via Docker container"
      implementation: "msdap_launcher_unix.sh / msdap_launcher_windows.ps1 launch the container and open RStudio Server at http://localhost:3839"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/docker/msdap_launcher_unix.sh#L68-L83"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/docker.md#L206-L211"
  defects:
    - summary: "Docker guide documents image tag 1.0.3 while the Dockerfile and launcher script at the same commit pin MS-DAP 1.2.3"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/docker.md#L194-L207"
    - summary: "Launcher script line 'MSDAP_IMAGE_LOCAL = $(docker images -q ...)' has spaces around '=', making it an invalid shell assignment (it would attempt to run a command named MSDAP_IMAGE_LOCAL), so the image-existence check cannot work as written"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/docker/msdap_launcher_unix.sh#L47-L53"
  not_run:
    - "The tool was not installed or executed (skill rule); the Docker image was not built or started, so the RStudio-in-browser environment was assessed only from the Dockerfile, launcher scripts and documentation."
    - "External deployments or assets outside this repository (e.g. GitHub release launcher scripts, any hosted shinyapps instance) were not checked; network access was limited to cloning the given repository."
    - "Whether the Excel-template workflow behaves as documented in specific spreadsheet applications (Excel, LibreOffice Calc) was not verified; only the R code that writes and reads the template was read."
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

# Skill

qpda-review, from https://github.com/wolski/qpda-partlist-review.git at 653580cc0dadec5e94e5dcb2ca0d88a3e5add982.

# Method

- Components cloned: msdap at 8af39053b3b0df82601ee63d75eda275b7cedf6a
- Commands run, verbatim, with their exit status:
  - `git init -q src/msdap && git -C src/msdap fetch -q --depth 1 https://github.com/ftwkoopmans/msdap 8af39053b3b0df82601ee63d75eda275b7cedf6a && git -C src/msdap checkout -q --detach FETCH_HEAD` — exit 0
  - `git -C src/msdap rev-parse HEAD` — exit 0, printed `8af39053b3b0df82601ee63d75eda275b7cedf6a`
  - `ls src/msdap`, `ls src/msdap/R src/msdap/inst src/msdap/examples src/msdap/tests`, `ls -R src/msdap/docker` — exit 0
  - `rg -il "shiny|gui|shinyapps|web app|reactable|dashboard" src/msdap --type md`, `rg -in "plotly|ggvis|reactive|viewer|browseURL|shiny" src/msdap/R src/msdap/inst`, `rg -in "shiny|shinyapps|webserver|web server" src/msdap -g '!*.png'`, `rg -in "interactive" src/msdap --glob '*.md' --glob '*.R' --glob '*.Rmd'` — exit 0 (the last two searches over R/ and inst/ returned no matches; the doc searches matched only the word "guide")
  - `grep -in "shiny\|web\|server\|app\b" src/msdap/DESCRIPTION src/msdap/NAMESPACE` — exit 0, no matches
  - `nl -ba` / `grep -n` reads of README.md, doc/userguide.md, doc/docker.md, doc/intro.md, R/quickstart.R, R/sample_metadata.R, R/report_as_rmarkdown.R, R/export_data_tables.R, inst/rmd/report.Rmd, docker/Dockerfile, docker/msdap_launcher_unix.sh — exit 0
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

MS-DAP at this commit is an R package plus a Docker container; it has no graphical user interface, no web application of its own, and no interactive result exploration — results are a static PDF QC report, Excel tables and vector figures, and all analysis configuration is done in R code. The only graphical (spreadsheet-based) configuration surface is an Excel template for sample metadata, groups and exclusion flags, which is why "graphical configuration" is recorded as unclear. The single criterion, UI-REP-EXPORT, is "not claimed": the tool does not offer an interface in which settings are chosen, so the reproducibility risk the criterion addresses does not arise; configuration is code and is rerunnable by design, and the QC report even embeds the executed R history and session info.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| UI-REP-EXPORT | not claimed | MS-DAP offers no interface for choosing analysis settings; configuration lives in R code, which is rerunnable by design. See 1. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| graphical configuration | unclear | Excel-template workflow: [write_template_for_sample_metadata()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/sample_metadata.R#L61-L140) / [import_sample_metadata()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/sample_metadata.R#L8-L20), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L114-L147). A spreadsheet template for sample metadata only; all analysis parameters are set in R code, so whether this counts as graphical configuration is undecided. |
| web application | not found | |
| interactive result exploration | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| browser-delivered RStudio environment via Docker container | [docker/msdap_launcher_unix.sh](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/docker/msdap_launcher_unix.sh#L68-L83) |

# Details

## 1. UI-REP-EXPORT: settings chosen in the interface

The UI part of MS-DAP at this commit consists of three things, none of which is a settings interface:

1. **Configuration is code.** Every analysis parameter (filters, normalization, rollup, DEA algorithms, thresholds, output options) is a named argument of `analysis_quickstart()` or of the individual step functions; the README quickstart and user guide demonstrate this end to end. There is no GUI, no shiny app and no web form anywhere in the package: searches for `shiny`, `plotly`, `reactive`, `dashboard`, `gui` and `web app` across `R/`, `inst/`, `DESCRIPTION` and `NAMESPACE` return nothing, and `NAMESPACE` (274 lines) exports only R functions.
2. **The only non-code surface is the Excel sample-metadata template.** `write_template_for_sample_metadata()` generates an .xlsx with a "samples" sheet (sample_id, shortname, exclude, group, plus inferred metadata columns) and an "instructions" tab; the user edits it in Excel or LibreOffice and re-imports it with `import_sample_metadata()`. This collects sample metadata and group labels — experimental design, not analysis settings — and it is the reason the "graphical configuration" row is marked unclear rather than found or not found.
3. **Results do not depend on any interface for reproducibility.** Because settings are code, they are rerunnable without any interface by construction, and the QC report documents them: the report embeds the R command history since the last import call ("automatically documenting the parameters/settings used", `inst/rmd/report.Rmd` L660-L692) and the full `devtools::session_info()` (L697-L704); the README states the PDF "includes documentation and information needed to reproduce results" (README.md L17-L21). The sample-metadata choices made in the Excel template are recorded with the results: the pipeline always writes `dataset$samples` to an xlsx and the whole `dataset` object (including `samples`) to `dataset.RData` (`R/quickstart.R` L259-L269).

Given that the tool does not offer an interface in which settings are chosen, the criterion's premise does not apply to this tool, so the verdict is "not claimed" rather than ✓ or ✗. The recording and rerunnability observed above (points 3) are consistent with the spirit of the criterion but cannot make a verdict on its letter, since no interface-based settings exist.

- [R/quickstart.R — analysis_quickstart parameters](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/quickstart.R#L78-L135)
- [README.md — quickstart: configuration via R code](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/README.md#L92-L135)
- [R/sample_metadata.R — write_template_for_sample_metadata()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/sample_metadata.R#L61-L140)
- [inst/rmd/report.Rmd — R command history section](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/inst/rmd/report.Rmd#L660-L692)
- [inst/rmd/report.Rmd — R session info section](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/inst/rmd/report.Rmd#L697-L704)
- [R/quickstart.R — sample metadata and dataset.RData written to output](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/quickstart.R#L259-L269)
- [NAMESPACE — exported functions, no UI entry points](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/NAMESPACE#L1-L62)

### Feature notes (supporting detail for the feature table)

- **graphical configuration (unclear).** Found: the Excel-template workflow (`write_template_for_sample_metadata()` at `R/sample_metadata.R` L61-L140, `import_sample_metadata()` at L8-L20), documented in `doc/userguide.md` L114-L147 and `README.md` L92-L102 ("Time to step away from R for a sec, and edit this template file in Excel or LibreOffice"). This is a graphical, spreadsheet-based way to enter sample metadata, group labels and exclusion flags, but it is external to the tool and covers only experimental design; no widget, dialog or GUI of MS-DAP itself was found for any setting. Left undecided for the maintainers.
- **web application (not found).** Neither documentation nor code offers an MS-DAP web application. The closest thing is the Docker container, which serves the third-party RStudio Server IDE in a browser at `http://localhost:3839` (`doc/docker.md` L206-L211: "You will be presented with a complete RStudio environment that contains MS-DAP!"; `docker/msdap_launcher_unix.sh` L68-L83; `docker/Dockerfile` L53-L55 configures RStudio Server's working directory). That is a browser-delivered IDE, not an MS-DAP web app, so the row is "not found" and the RStudio environment is proposed as a new feature row instead.
- **interactive result exploration (not found).** Results are static: a single PDF QC report (`generate_pdf_report()`, `inst/rmd/report.Rmd`), Excel data tables and vector-graphics figures (README.md L74-L79). The plot functions (`plot_volcano()`, `plot_sample_pca__sample_in_contrast()`, etc., NAMESPACE L78-L83) produce static ggplot objects; searches for `plotly`, `reactive`, `viewer` and `shiny` across `R/` and `inst/` returned no matches. No interactive exploration of results is offered.

# Defects noticed

- The Docker guide instructs users to `docker pull ftwkoopmans/msdap:1.0.3` and shows the matching `docker run` command ([doc/docker.md L194-L207](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/docker.md#L194-L207)), while the Dockerfile at the same commit installs `msdap_1.2.3.tar.gz` ([docker/Dockerfile L33-L37](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/docker/Dockerfile#L33-L37)) and the launcher script pins `VERSION="1.2.3"` ([docker/msdap_launcher_unix.sh L6](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/docker/msdap_launcher_unix.sh#L6)).
- The launcher script's image-existence check is not a valid shell assignment: `MSDAP_IMAGE_LOCAL = $(docker images -q ftwkoopmans/msdap:"$VERSION")` has spaces around `=`, so a POSIX shell would attempt to execute a command named `MSDAP_IMAGE_LOCAL` rather than assign the variable ([docker/msdap_launcher_unix.sh L47-L53](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/docker/msdap_launcher_unix.sh#L47-L53)). Observed by reading only; the script was not executed.

Neither defect changes a verdict.

# Not run

- The tool was not installed or executed (skill rule); the Docker image was not built or started, so the RStudio-in-browser environment was assessed only from the Dockerfile, launcher scripts and documentation.
- External deployments or assets outside this repository (e.g. GitHub release launcher scripts, any hosted shinyapps instance) were not checked; network access was limited to cloning the given repository.
- Whether the Excel-template workflow behaves as documented in specific spreadsheet applications (Excel, LibreOffice Calc) was not verified; only the R code that writes and reads the template was read.