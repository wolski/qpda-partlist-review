---
title: "prepaired — UI: AI-assisted part review"
author: "qpda-review (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: prepaired
  part: ui
  components:
    - name: PrePAIReD
      repository: https://github.com/Ralser-lab/PrePAIReD
      version: 5269d1639d8ce5c39d3073b47224da1f4b5d1df4
      commit: 5269d1639d8ce5c39d3073b47224da1f4b5d1df4
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: UI-REP-EXPORT
      verdict: "✓"
      reason: "Interface settings are written to the four configuration files, copied into run_history/ with the results, and the run record documents how to rerun without the GUI. See 1."
  features:
    - label: graphical configuration
      status: "found"
      implementation: "Initialization/gui.py — MainWindow, ConfigPanel, WorkflowListPanel, GlobalSettingsPanel (run via `python gui.py`)"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/gui.py#L3494-L3642"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L358-L372"
    - label: web application
      status: "not found"
    - label: interactive result exploration
      status: "not found"
  new_features: []
  defects:
    - summary: "README links to docs/Manual_alpha_version.pdf, but the manual file present at this commit is docs/Manual_PrePAIReD.pdf (three broken links)."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L17"
    - summary: "README says Config_data.txt 'is not generated and must be created manually', but the GUI's write_output always writes it via write_config_data."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L372"
    - summary: "README run example runs `python gui.py` from the working data directory, but the GUI script lives at Initialization/gui.py."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L615-L618"
  not_run:
    - "The GUI and the Nextflow pipeline were not executed; no tool dependency (PySide6, Nextflow, Docker) was installed or run. All evidence is source-traced from code, documentation and tests."
    - "The GUI's runtime behaviour (layout, widget interaction, saving/loading) was assessed from source only; it was not launched."
    - "The manual was read via pdftotext extraction of docs/Manual_PrePAIReD.pdf; the PDF itself was not rendered."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: prepaired
> Part: ui
> Components, each to be cloned at the given version:
> - PrePAIReD: https://github.com/Ralser-lab/PrePAIReD at 5269d1639d8ce5c39d3073b47224da1f4b5d1df4
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin at <repository>/skills/qpda-review/SKILL.md.

# Method

- Components cloned: PrePAIReD at `5269d1639d8ce5c39d3073b47224da1f4b5d1df4` (`git rev-parse HEAD`).
- Commands run, verbatim, with their exit status:
  - `git init -q src/PrePAIReD` — exit 0
  - `git -C src/PrePAIReD fetch -q --depth 1 https://github.com/Ralser-lab/PrePAIReD 5269d1639d8ce5c39d3073b47224da1f4b5d1df4` — exit 0
  - `git -C src/PrePAIReD checkout -q --detach FETCH_HEAD` — exit 0
  - `git -C src/PrePAIReD rev-parse HEAD` — exit 0 (`5269d1639d8ce5c39d3073b47224da1f4b5d1df4`)
  - `pdftotext docs/Manual_PrePAIReD.pdf /tmp/manual.txt` — exit 0
  - Various read-only inspections (`ls`, `nl -ba`, `grep -n`, `cat`) of the checked-out files.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

PrePAIReD exposes a desktop Qt (PySide6) GUI in `Initialization/gui.py` for graphically building the preprocessing workflow and configuring every module's parameters; it is deliberately "disconnected from Nextflow" and only generates the four configuration files that a subsequent non-interactive `nextflow run` consumes. The part therefore fully claims "graphical configuration" and records the chosen settings with the run (so the one criterion is met), but it offers neither a web application nor interactive result exploration.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| UI-REP-EXPORT | ✓ | Interface settings are written to Parameters.txt / Config.txt / Config_evaluation.txt / Config_data.txt, copied into run_history/ with the results, and the run record states how to rerun without the GUI. See 1. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| graphical configuration | found | [`Initialization/gui.py`](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/gui.py#L3494-L3642), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L358-L372) |
| web application | not found | |
| interactive result exploration | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| *(none)* | |

# Details

## 1. UI-REP-EXPORT: settings recorded with the results and rerunnable without the interface

The GUI's "Generate Files" button (`generate_files`) collects the workflow, global settings and per-step parameters and hands them to `gui_funcs.write_output`, which writes the four configuration files the pipeline reads: `Config.txt`, `Config_evaluation.txt`, `Parameters.txt` and `Config_data.txt`.

- [`Initialization/gui.py` `generate_files`](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/gui.py#L3459-L3489) reads `workflow_dict`, `workdir`, `data_fp`, `metadata_fp`, `rerun`/`rerun_start` and `docker_setup` from the widgets, then calls `gui_funcs.write_output(...)`.
- [`Initialization/gui_funcs.py` `write_output`](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/gui_funcs.py#L830-L871) writes `Config.txt` (line 863), `Config_evaluation.txt` (line 864), `Parameters.txt` (line 865) and `Config_data.txt` (line 870).
- [`Initialization/gui_funcs.py` `write_config_data`](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/gui_funcs.py#L748-L758) writes `WORKING_PATH`, `ORIGINALDATA`, `METADATA` and `EXTRA_INPUT_FILES` into `Config_data.txt`.

These settings are recorded with the results of a run. `nextflow.nf` captures the four settings files at the start of the run and, on successful completion, copies them into `run_history/<timestamp>_<newrun|rerun_from_<step>>/` together with `run_info.txt` and the run outputs.

- [`nextflow.nf` RUN HISTORY design](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L203-L232) documents that `Config.txt`, `Config_data.txt`, `Config_evaluation.txt`, `Parameters.txt` are saved to `run_history/` per successful run.
- [`nextflow.nf` `writeRunHistory`](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L282-L337) writes the copies and the `run_info.txt`; lines 324-329 state: "To repeat this run, or restart from the same step with the same settings: copy Config.txt and Parameters.txt ... from this folder back to their original location (or load them in the GUI), then start the pipeline again."
- [`nextflow.nf` `captureSettings`](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1784-L1790) reads the four files plus the imputation-procedures file at the start of the run.

Because the pipeline itself is a non-interactive `nextflow run` driven by those files (see README), the settings chosen in the interface can be rerun without the interface. The README documents the same record: the history "can contain startup copies of the four settings files", and to repeat a run you "restore the applicable settings and inputs ... and use the recorded command, code, and image".

- [README.md Run History and Reproducibility](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L695-L702)
- [README.md Configuration and Parameter Files](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L358-L372)

One caveat: the history is written only when the run completes successfully (a failed run writes nothing, leaving the settings only in the working folder). This is consistent with the documented design ("A failed or interrupted run writes nothing") and does not contradict the criterion, so the verdict is ✓.

## 2. Feature: graphical configuration

The GUI is a desktop PySide6/Qt application in `Initialization/gui.py`. `MainWindow` assembles four panels — "Available Modules", "Settings" (global settings), "Workflow", and "Configuration" — and enables them only after input data load successfully. The workflow is built by adding/removing/reordering steps, and each step's flags and parameters are configured in the `ConfigPanel`/`DynamicParameterConfig` widgets.

- [`Initialization/gui.py` `MainWindow`](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/gui.py#L3494-L3642) builds the four-panel layout, the step list, and the connections; the app entry point is at lines 3630-3642 (`python gui.py`).
- [`Initialization/gui.py` `WorkflowListPanel`](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/gui.py#L3269-L3360) provides add/remove/reorder of steps and the Save configuration / Load configuration / Generate Files buttons.
- [`Initialization/gui.py` `ConfigPanel` and `DynamicParameterConfig`](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/gui.py#L61-L234) render the per-step flag and parameter widgets.

The README documents this as the way to create the input files: "All files are automatically generated by Initialization/gui.py", and the example run "Prepare the required input files ... running: `python gui.py`".

- [README.md Configuration and Parameter Files](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L358-L372)
- [README.md Example Commands](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L615-L621)

## 3. Feature: web application

Searched the whole repository (Python, R, Nextflow, Markdown, config, Dockerfile) for web frameworks or a browser interface. No Flask/Streamlit/Dash/Django/Gradio, no HTTP server, no HTML front-end, no browser-based entry point exists. The only UI is the desktop Qt GUI in `Initialization/gui.py` (imports `PySide6.QtWidgets`). The "web application" feature is not found.

- [`Initialization/gui.py` imports](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/gui.py#L34-L41) show a Qt desktop stack, not a web framework.
- [README.md Requirements](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L43-L52) list Docker, Java, Nextflow and (for the generator) Python — no browser-based service.

## 4. Feature: interactive result exploration

The GUI's role is configuration/parameter generation only. It does not open, plot or explore analysis results; results are delivered as static outputs (numbered `data_<n>.tsv` tables, per-step figure folders, and a carried-forward `report.pdf`). The per-module Tkinter prompts (described in the manual) are for manually selecting input/output paths when a module is run standalone, not for exploring results. No interactive result viewer (e.g. a table browser, interactive plots, or a results dashboard) was found.

- [`Initialization/gui.py` `MainWindow`](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/gui.py#L3498-L3569) is a parameter-generation window ("Parameter Generation"), with no results view.
- [README.md Folder Structure Example](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L656-L682) lists outputs as static tables, figures and a PDF.

# Defects noticed

- README links to `docs/Manual_alpha_version.pdf` (lines 17, 368, 621), but the manual present at this commit is `docs/Manual_PrePAIReD.pdf`; the three links are broken. ([README.md#L17](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L17))
- README line 372 states "`Config_data.txt` is not generated and must be created manually", yet the GUI's `write_output` always writes it via `write_config_data` ([README.md#L372](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L372) vs [gui_funcs.py#L748-L758](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/gui_funcs.py#L748-L758)).
- The README run example says to run `python gui.py` from the working data directory, but the script is at `Initialization/gui.py` ([README.md#L615-L618](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L615-L618)).

# Not run

- The GUI and the Nextflow pipeline were not executed; no tool dependency (PySide6, Nextflow, Docker) was installed or run. All evidence is source-traced from code, documentation and tests.
- The GUI's runtime behaviour (layout, widget interaction, saving/loading) was assessed from source only; it was not launched.
- The manual was read via `pdftotext` extraction of `docs/Manual_PrePAIReD.pdf`; the PDF itself was not rendered.
