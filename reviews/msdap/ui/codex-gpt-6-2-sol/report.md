---
title: "msdap — UI: AI-assisted part review"
author: "Codex (AI-assisted, Codex / GPT-6)"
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
  harness: Codex
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: UI-REP-EXPORT
      verdict: "not claimed"
      reason: "The documented workflow sets analysis options in R and offers no interface for choosing them. See 1."
  features:
    - label: graphical configuration
      status: "unclear"
      implementation: "write_template_for_sample_metadata() and import_sample_metadata()"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/sample_metadata.R#L113-L139"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/README.md#L92-L102"
      note: "The editable workbook covers sample metadata. Analysis settings are supplied through R function arguments."
    - label: web application
      status: "not found"
    - label: interactive result exploration
      status: "not found"
  new_features: []
  defects:
    - summary: "The Docker guide says the launcher opens a browser, but the Unix launcher asks Linux users to open it manually."
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/docker/msdap_launcher_unix.sh#L68-L83"
  not_run:
    - "MS-DAP, its dependencies, Docker launchers, examples, and tests were not installed or executed under the source-only review protocol. Browser behavior and generated outputs were checked in source only."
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

qpda-review, from local plugin.

# Method

- Components cloned: msdap at `8af39053b3b0df82601ee63d75eda275b7cedf6a`.
- Commands run, verbatim, with their exit status:

  - Exit 0 for the following combined invocation:

    ```sh
    cat .agents/skills/qpda-review/SKILL.md
    ls -a
    ```

  - `git init -q src/msdap` — exit 0.
  - `cat .agents/skills/qpda-review/references/report-template.md` — exit 0.
  - `rg -A 55 'id: ui' .agents/skills/qpda-review/references/partlist.yaml` — exit 0.
  - `git -C src/msdap fetch -q --depth 1 https://github.com/ftwkoopmans/msdap 8af39053b3b0df82601ee63d75eda275b7cedf6a` — exit 0.
  - `git -C src/msdap checkout -q --detach FETCH_HEAD` — exit 0.
  - `git -C src/msdap rev-parse HEAD` — exit 0.
  - `rg --files src/msdap` — exit 0.
  - `rg -in 'shiny|plotly|interactive|graphical|web app|rstudio|htmlwidget|launch|GUI\b' src/msdap -g '*.R' -g '*.Rmd' -g '*.md' -g '*.Rd' -g 'DESCRIPTION'` — exit 0.
  - `ls -a .agents/skills/qpda-review` — exit 0.
  - `head -30 harness.log` — exit 0.
  - `ls -a src/msdap` — exit 0.
  - `rg --files src/msdap -g '*test*' -g '*launcher*' -g '*Docker*' -g '*.js' -g '*.html' -g '*.py' -g '*.qmd'` — exit 0.
  - `rg -n 'pipeline\(|PDF|Excel|report|R package' src/msdap/README.md` — exit 0.
  - `rg -n 'RStudio|3839|New File|pipeline\(' src/msdap/doc/docker.md` — exit 0.
  - `rg -n 'pipeline =|generate_pdf_report|pdf_document|write.csv|saveRDS|savehistory' src/msdap/R src/msdap/inst/rmd` — exit 0.
  - `rg -n -i 'web application|graphical configuration|interactive result exploration|UI-REP-EXPORT' .agents/skills/qpda-review/references` — exit 0.
  - `git --no-optional-locks -C src/msdap status --short` — exit 0.
  - `nl -ba src/msdap/README.md` — exit 0.
  - `nl -ba src/msdap/docker/msdap_launcher_unix.sh` — exit 0.
  - `nl -ba src/msdap/docker/Dockerfile` — exit 0.
  - `nl -ba src/msdap/R/quickstart.R` — exit 0.
  - `rg -n 'write_template_for_sample_metadata|dataValidation|read_excel|read.xlsx|addWorksheet|import_sample_metadata =' src/msdap/R` — exit 0.
  - `rg -in 'ui|shiny|plotly|widget|html|rstudio|test_that|source\(' src/msdap/tests -g '*.R'` — exit 0.
  - `rg -in 'plotly|ggiraph|shiny|htmlwidgets|DT::|datatable\(|identify\(|locator\(|manipulate\(|browseURL|tcltk|svDialogs|file.choose|select.list|readline|rstudioapi::' src/msdap` — exit 0.
  - `nl -ba src/msdap/NAMESPACE` — exit 0.
  - `nl -ba src/msdap/doc/docker.md` — exit 0.
  - `nl -ba src/msdap/man/write_template_for_sample_metadata.Rd` — exit 0.
  - `nl -ba src/msdap/man/generate_pdf_report.Rd` — exit 0.
  - `nl -ba src/msdap/inst/rmd/report.Rmd` — exit 0.
  - `nl -ba src/msdap/R/sample_metadata.R` — exit 0.
  - `nl -ba src/msdap/R/report_as_rmarkdown.R` — exit 0.
  - `nl -ba src/msdap/tests/testthat/test_dea_reproducibility.R` — exit 0.
  - `rg -n 'shiny|plotly|widget|RStudio|sample_metadata|generate_pdf_report' src/msdap/tests` — exit 0.

- Nothing of the tool was installed or executed. Test sources were inspected. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

MS-DAP runs from R code, including when RStudio is accessed through a browser via Docker. Its editable sample metadata workbook partly matches graphical configuration, and the documented outputs are a PDF report and data files. The criterion for exporting settings chosen in an interface is not claimed.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| UI-REP-EXPORT | not claimed | The documented workflow sets analysis options in R and offers no interface for choosing them. See 1. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| graphical configuration | unclear | [`write_template_for_sample_metadata() and import_sample_metadata()`](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/sample_metadata.R#L113-L139), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/README.md#L92-L102). The editable workbook covers sample metadata. Analysis settings are supplied through R function arguments. |
| web application | not found | |
| interactive result exploration | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| none | |

# Details

## 1. UI-REP-EXPORT: Recording and rerunning interface settings

The documented workflow enters contrasts and analysis parameters in R calls. The Docker launcher exposes RStudio in a browser, and the guide directs users to create and run an R script there. The workbook can supply group, exclusion, and other sample metadata through `import_sample_metadata()`, which reads those values into the dataset. The workbook covers sample metadata, while filtering, normalization, and statistical settings are specified in the R script. The criterion therefore has no graphical analysis settings to evaluate.

The pipeline exports sample metadata, statistical results, a serialized dataset, and an optional QC PDF. PDF generation attempts to capture R command history, and the report template can print those commands. This records commands from the R session when available. The documented result workflow opens the generated files, starting with the PDF. The package exports R plotting functions, and the source, documentation, and test search found no package-specific interactive result viewer or GUI settings export.

- [R workflow for sample metadata, contrasts and pipeline options](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/README.md#L92-L140)
- [Docker launcher exposes RStudio](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/docker/msdap_launcher_unix.sh#L68-L83)
- [Docker guide workflow in the RStudio script editor](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/docker.md#L254-L265)
- [Sample metadata importer](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/sample_metadata.R#L8-L19)
- [Pipeline result exports and QC report call](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/quickstart.R#L259-L286)
- [Report generator captures R command history](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/report_as_rmarkdown.R#L129-L145)
- [PDF template prints R command history](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/inst/rmd/report.Rmd#L660-L684)
- [Exported plotting and summary functions](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/NAMESPACE#L78-L86)

# Defects noticed

- The Docker guide says the launcher opens a browser, but the Unix launcher asks Linux users to open it manually. [Docker guide](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/docker.md#L163-L170), [Unix launcher](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/docker/msdap_launcher_unix.sh#L68-L83)

# Not run

- MS-DAP, its dependencies, Docker launchers, examples, and tests were not installed or executed under the source-only review protocol. Browser behavior and generated outputs were checked in source only.
