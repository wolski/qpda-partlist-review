---
title: "msdap — UI: AI-assisted part review"
author: "wolski (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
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
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: UI-REP-EXPORT
      verdict: "✓"
      reason: "The QC report records the R command history (the settings/parameters used) and the R session info with the results, and the recorded code can be rerun without the interface. See 1."
  features:
    - label: graphical configuration
      status: "not found"
    - label: web application
      status: "not found"
    - label: interactive result exploration
      status: "not found"
  new_features: []
  defects:
    - summary: "The Unix launcher's 'is image available locally' check is invalid shell (spaces around '='), so the script always runs docker pull instead of only when the image is absent."
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/docker/msdap_launcher_unix.sh#L47-L49"
  not_run:
    - "The Docker container and RStudio Server were not started; the tool and its code were never executed."
    - "Report rendering (which would confirm the R command history and session info are captured in a produced report) was not run."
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

qpda-review, from https://github.com/wolski/qpda-partlist-review.git at 17f899caadb54377cae8f87b8789cb8f7b2c3962.

# Method

- Components cloned: msdap at `8af39053b3b0df82601ee63d75eda275b7cedf6a`.
- Commands run, verbatim, with their exit status:
  - `git init -q src/msdap && git -C src/msdap fetch -q --depth 1 https://github.com/ftwkoopmans/msdap 8af39053b3b0df82601ee63d75eda275b7cedf6a && git -C src/msdap checkout -q --detach FETCH_HEAD` — exit 0
  - `git -C src/msdap rev-parse HEAD` — exit 0, printed `8af39053b3b0df82601ee63d75eda275b7cedf6a`
  - read-only inspection (`ls`, `grep`, `nl`, `find`, `cat`) of the repository
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

MS-DAP's "UI" is not a tool-specific interface: the pipeline is driven entirely from the generic RStudio IDE (installed locally, or served over the web as RStudio Server inside the bundled Docker container). It offers no graphical configuration of the analysis (parameters are set in R code), no dedicated MS-DAP web application (the web browser is pointed at RStudio Server, not an MS-DAP app), and no interactive result-exploration UI (results are a static PDF report and exported tables). The single criterion, UI-REP-EXPORT, is nevertheless met: the generated QC report records the R command history (the settings/parameters used) and the R session info with the results, and that recorded code can be rerun without the interface.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| UI-REP-EXPORT | ✓ | The report records the R command history (settings) and R session info, and the code can be rerun. See 1. |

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

## 1. UI-REP-EXPORT: settings chosen in the interface are recorded and rerunnable

The pipeline's single entry point, `analysis_quickstart()`, takes all analysis settings as R function arguments (filtering thresholds, normalisation and DEA algorithms, output options). The user therefore "chooses settings" by writing R code in RStudio. When a QC report is generated, that code is captured and written into the report: `generate_pdf_report()` saves the R command history to a `.Rhistory` file and passes it to the report template, which prints it in an "R command history" section and, in an "R session info" section, records the platform and all R package versions. Together these document the settings used and provide the code to re-run the analysis without the RStudio interface.

The recording is conditional on the user executing the code interactively (via RStudio's "run", not `source()`), which the report itself documents; this is a documented design constraint rather than an unrecorded gap.

- [`analysis_quickstart()` takes all settings as R arguments](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/quickstart.R#L107-L137)
- [`generate_pdf_report()` saves the R command history for the report](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/report_as_rmarkdown.R#L129-L144)
- [Report "R command history" section documenting the parameters/settings used](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/inst/rmd/report.Rmd#L661-L692)
- [Report "R session info" section documenting platform and package versions](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/inst/rmd/report.Rmd#L697-L700)
- [README: the QC report "includes documentation and information needed to reproduce results"](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/README.md#L12-L21)

# Defects noticed

- The Unix Docker launcher's local-image check is invalid shell: `MSDAP_IMAGE_LOCAL = $(docker images ...)` has spaces around `=`, so it is parsed as a command invocation rather than an assignment. The intended behaviour ("test if image is available locally. if not, docker pull") is therefore not performed; `$MSDAP_IMAGE_LOCAL` stays empty and `docker pull` always runs. The Windows launcher has no such problem (it uses `$msdap_image_local = (...)` without spaces).
  - [msdap_launcher_unix.sh](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/docker/msdap_launcher_unix.sh#L47-L49)
  - [msdap_launcher_windows.ps1 uses no spaces around `=`](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/docker/msdap_launcher_windows.ps1#L51-L52)

# Not run

- The Docker container and the RStudio Server it exposes were not started, so the web interface at `localhost:3839` was not exercised.
- Report rendering was not executed, so the capture of the R command history and session info was not verified at runtime (it is read from the template and the generating code).
- No tool code, examples, vignettes, build or tests were run; only source and documentation were read.
