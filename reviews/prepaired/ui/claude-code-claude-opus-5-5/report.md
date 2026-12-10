---
title: "prepaired — UI: AI-assisted part review"
author: "Reviewer accountable for this run (AI-assisted, claude-code version not recorded / claude-opus-5-5)"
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
  harness: claude-code (version not recorded)
  model: claude-opus-5-5
  skill: qpda-review
  verdicts:
    - criterion: UI-REP-EXPORT
      verdict: "✓"
      reason: "The GUI writes plain-text settings files (Parameters.txt, Config.txt, Config_evaluation.txt, Config_data.txt) that the GUI-independent Nextflow run consumes and copies into run_history/ with run_info.txt. See 1."
  features:
    - label: graphical configuration
      status: "found"
      implementation: "Initialization/gui.py (PySide6 window 'Parameter Generation'): Add Selected Step, per-step Configuration panel, Save/Load configuration (JSON), Generate Files"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/gui.py#L3494-L3612"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L366-L368"
    - label: web application
      status: "not found"
    - label: interactive result exploration
      status: "not found"
  new_features: []
  defects:
    - summary: "README links the manual as docs/Manual_alpha_version.pdf, but the repository only contains docs/Manual_PrePAIReD.pdf."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L17-L17"
    - summary: "run_info.txt tells users they can load the saved Config.txt/Parameters.txt in the GUI, but the GUI loads only its own JSON; Config.txt is read only to fill the rerun step list, and Parameters.txt is never read."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L324-L329"
    - summary: "README says Config_data.txt is not generated and must be created by hand, but the GUI's write_output writes Config_data.txt."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/gui_funcs.py#L748-L757"
  not_run:
    - "The GUI was not launched (ground rules: no tool code is executed), so the widget behaviour and the files it actually writes were traced from source only."
    - "The PDF manual (docs/Manual_PrePAIReD.pdf) was read for pages 1-4 and 21-23 only (GUI chapter 3.1). A PDF cannot be line-anchored, so the documentation links point to the README."
    - "The repository has no automated tests for the GUI to read."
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

qpda-review, from local plugin (commit not known).

# Method

- Components cloned: PrePAIReD at 5269d1639d8ce5c39d3073b47224da1f4b5d1df4
- Commands run, verbatim, with their exit status (all exit 0):
  - `git init -q src/PrePAIReD && git -C src/PrePAIReD fetch -q --depth 1 https://github.com/Ralser-lab/PrePAIReD 5269d1639d8ce5c39d3073b47224da1f4b5d1df4 && git -C src/PrePAIReD checkout -q --detach FETCH_HEAD && git -C src/PrePAIReD rev-parse HEAD`
  - `find src/PrePAIReD -not -path '*/.git/*' -type f`
  - `nl -ba src/PrePAIReD/README.md`; `nl -ba src/PrePAIReD/Initialization/README.md`
  - `grep -n -i -E "gui|interface|param|initiali|json|tkinter|streamlit|shiny|browser|interactive|report|html" src/PrePAIReD/README.md`
  - `sed -n 355,400p src/PrePAIReD/README.md`; `sed -n 610,705p src/PrePAIReD/README.md`
  - `wc -l` on the four Initialization Python files
  - `grep -n -E "^import|^from|^def |^class |..." src/PrePAIReD/Initialization/gui.py`
  - `nl -ba src/PrePAIReD/Initialization/gui.py | sed -n 1,60p`, `... 3011,3060p`, `... 3230,3642p`
  - `grep -n -E "^def |open\(|\.txt|json" src/PrePAIReD/Initialization/gui_funcs.py`
  - `nl -ba src/PrePAIReD/Initialization/gui_funcs.py | sed -n 267,300p`, `... 529,600p`, `... 720,872p`
  - `grep -n -E "run_history|Parameters.txt|Config.txt|..." src/PrePAIReD/nextflow.nf`
  - `nl -ba src/PrePAIReD/nextflow.nf | sed -n 200,235p`, `... 280,335p`, `... 1775,1800p`
  - `grep -n -i -E "config_data|^def |gui" src/PrePAIReD/Initialization/parameter_generation.py`
  - `grep -rn -i -l -E "plotly|bokeh|dash|streamlit|shiny|flask|panel|ipywidgets|html" src/PrePAIReD --include=...` and a follow-up `grep -n` on the matching files
  - `nl -ba src/PrePAIReD/Initialization/Initialize.py | sed -n 1,80p`; `nl -ba src/PrePAIReD/example/README.md`
  - `grep -n -i -E "gui|graphical|interface"` on REPRODUCIBILITY.md and the module READMEs (no matches, exit 1)
  - Read tool on docs/Manual_PrePAIReD.pdf, pages 1-4 and 21-23
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

PrePAIReD's interactive part is a desktop PySide6 GUI (`Initialization/gui.py`). It builds the workflow (step order, methods, parameters) and writes the plain-text settings files that the Nextflow pipeline then runs without the GUI. There is no web application and no interactive way to explore results; results come as PDF reports and tables. The single criterion, UI-REP-EXPORT, is met: settings chosen in the GUI end up in text files that are copied into `run_history/` for each successful run and can be rerun from the command line.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| UI-REP-EXPORT | ✓ | The GUI writes plain-text settings files that the GUI-independent Nextflow run consumes and copies into run_history/ with run_info.txt. See 1. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| graphical configuration | found | [gui.py MainWindow / WorkflowListPanel](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/gui.py#L3494-L3612), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L366-L368) (also README L616-L621 and manual §3.1, pp. 19-23) |
| web application | not found | |
| interactive result exploration | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| none | |

Where I looked for the rows marked not found: the README, the Initialization/modules/example READMEs, REPRODUCIBILITY.md, and the manual's table of contents. I also searched all `.py`, `.R`, `.txt`, `.yml` and `.md` files for web or interactive frameworks (plotly, bokeh, dash, streamlit, shiny, flask, ipywidgets, html). The only matches were ggplot `linetype = "dashed"` and unrelated text. Results go to `report.pdf`, figure folders and TSV tables (README L660-L687). The example Jupyter notebook demonstrates calling the modules (example/README.md L1); it is not an interface for exploring results.

# Details

## 1. UI-REP-EXPORT: GUI settings are written to text files, archived with the run, and rerunnable without the GUI

The GUI's "Generate Files" button calls `gui_funcs.write_output` (gui.py L3459-L3489). That function writes `Config.txt` (run type and step order), `Config_evaluation.txt`, `Parameters.txt` (every step's flags and parameters) and `Config_data.txt` (input paths) into the working directory (gui_funcs.py L862-L870, L292-L298, L570-L586, L748-L757). The GUI can also save its full state, including global settings, step list and params, as JSON (gui.py L3361-L3404) and reload it (L3407-L3457). The manual states that the GUI is disconnected from Nextflow and only generates these files (manual p. 21, "Note for usage of the GUI"). The pipeline runs with `nextflow run .../nextflow.nf` without the GUI (README L623-L627). `Parameters.txt` can also be written by the script `parameter_generation.py` (README L370).

At the start of a run, the pipeline reads the four settings files and any imputation procedures file into memory (nextflow.nf L1784-L1790). On successful completion, `writeRunHistory` copies them into `run_history/<timestamp>_<newrun|rerun_from_step>/` together with `run_info.txt`. That record holds code version, image and SHA-256 checksums of the data, plus instructions for repeating the run (nextflow.nf L203-L231, L282-L330; README L695-L701). So the settings chosen in the interface are recorded with the results and can be rerun without it. One limit, which does not change the verdict: only successful runs write a history entry, and the GUI's own JSON is saved wherever the user chooses rather than with the results. The text files carry the same settings, though.

- [GUI Generate Files handler](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/gui.py#L3459-L3489)
- [GUI save/load JSON configuration](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/gui.py#L3361-L3457)
- [write_output writes the settings files](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/gui_funcs.py#L862-L870)
- [Parameters.txt writer](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/gui_funcs.py#L570-L586)
- [Run history design comment](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L203-L231)
- [Settings captured at run start](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1784-L1790)
- [writeRunHistory copies settings and writes run_info.txt](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L282-L330)
- [README: run history and reproducibility](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L695-L701)
- [README: GUI generates files, then nextflow run](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L616-L627)

# Defects noticed

- The README links the manual as `docs/Manual_alpha_version.pdf` (L17, also L368 and L621), but the repository at this commit contains only `docs/Manual_PrePAIReD.pdf`. [README L17](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L17-L17)
- `run_info.txt` tells users to copy the saved `Config.txt`/`Parameters.txt` back "(or load them in the GUI)". The GUI's "Load configuration" only accepts its own JSON format (gui.py L3407-L3420). `Config.txt` is read only to fill the rerun-step dropdown (gui.py L3253-L3263), and nothing in the GUI reads `Parameters.txt`. [nextflow.nf L324-L329](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L324-L329)
- The README says `Config_data.txt` "is not generated and must be created manually" (L372), and the manual lists only three generated files (p. 23). However, `gui_funcs.write_output` also writes `Config_data.txt`. [gui_funcs.py L748-L757](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/gui_funcs.py#L748-L757)

# Not run

- The GUI was not launched (no tool code is executed), so widget behaviour and the files it writes were traced from source only.
- The PDF manual was read only for pages 1-4 and 21-23 (GUI chapter). PDF content cannot be line-anchored, so the documentation links point to the README.
- The repository has no automated GUI tests to read.
