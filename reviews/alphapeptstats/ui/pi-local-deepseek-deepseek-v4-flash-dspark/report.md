---
title: "alphapeptstats — UI: AI-assisted part review"
author: "wolski (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: alphapeptstats
  part: ui
  components:
    - name: alphapeptstats
      repository: https://github.com/MannLabs/alphapeptstats
      version: cfcaf9092a3b45b701d24519ac5be031032f5b06
      commit: cfcaf9092a3b45b701d24519ac5be031032f5b06
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: UI-REP-EXPORT
      verdict: "✗"
      reason: "Analysis parameters are recorded with each result, but there is no documented way to rerun the recorded settings without the interface; the session is a cloudpickled GUI state and the 'analysis info' download is a CSV of parameter values, not a runnable config. See 1."
  features:
    - label: graphical configuration
      status: "found"
      implementation: "Streamlit widget pages and the AnalysisComponent.show_widget classes in alphastats/gui/utils/analysis.py (e.g. AbstractGroupCompareAnalysis.show_widget, DifferentialExpressionTwoGroupsAnalysis.show_widget) driven from pages_/05_Analysis.py"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis.py#L108-L180"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/README.md#L29-L32"
    - label: web application
      status: "found"
      implementation: "Streamlit web app launched by alphastats/gui/gui.py (streamlit run AlphaPeptStats.py) with the page navigation in alphastats/gui/AlphaPeptStats.py"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/gui.py#L1-L23"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/README.md#L20-L23"
    - label: interactive result exploration
      status: "found"
      implementation: "pages_/07_Results.py plus the ResultComponent display/annotation widgets in alphastats/gui/utils/result.py (display-selection radio, plot options, data-annotation options)"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/result.py#L95-L141"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/functions.rst#L14-L15"
  new_features: []
  defects:
    - summary: "README documents `alphastats gui` as the command to start the GUI, but pyproject.toml registers the console script `alphastats` to run the GUI directly, with no `gui` subcommand."
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/README.md#L67-L72"
    - summary: "Home page help text contains a typo ('onm' for 'on') in the save-session instruction."
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/pages_/01_Home.py#L59-L62"
  not_run:
    - "The externally hosted Streamlit app (https://mannlabs-alphapeptstats-alphastatsguialphapeptstats-qyzgwd.streamlit.app/) referenced in the README was not inspected; it is outside the cloned repository."
    - "Nothing of the tool was installed or executed; the GUI was not run and its tests were read, not executed, so interactive behaviour was assessed from source only."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: alphapeptstats
> Part: ui
> Components, each to be cloned at the given version:
> - alphapeptstats: https://github.com/MannLabs/alphapeptstats at cfcaf9092a3b45b701d24519ac5be031032f5b06
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from the local plugin at `<repository>/skills/qpda-review`.

# Method

- Components cloned: alphapeptstats at `cfcaf9092a3b45b701d24519ac5be031032f5b06` (git rev-parse HEAD).
- Commands run, verbatim, with their exit status:
  - `git init -q src/alphapeptstats && git -C src/alphapeptstats fetch -q --depth 1 https://github.com/MannLabs/alphapeptstats cfcaf9092a3b45b701d24519ac5be031032f5b06 && git -C src/alphapeptstats checkout -q --detach FETCH_HEAD` — exit 0
  - `git -C src/alphapeptstats rev-parse HEAD` — exit 0, output `cfcaf9092a3b45b701d24519ac5be031032f5b06`
  - Read-only inspection of the repository (`ls`, `nl -ba`, `rg`, `sed -n`) was used to locate and line-number the GUI code, its documentation and its tests; all such commands returned exit 0.
- Nothing of the tool was installed or executed; the tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

The `ui` part is delivered as a Streamlit web application that provides graphical configuration of the analysis and interactive exploration of results. All three feature rows (graphical configuration, web application, interactive result exploration) are found; the single reproducibility criterion, which asks that interface settings be recorded with the results and rerun without the interface, is only partly met and is therefore marked ✗.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| UI-REP-EXPORT | ✗ | Parameters are recorded with each result, but no documented path exists to rerun them without the interface. See 1. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| graphical configuration | found | [AnalysisComponent widgets](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis.py#L108-L180), [analysis page](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/pages_/05_Analysis.py#L56-L86), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/README.md#L29-L32) |
| web application | found | [gui.py launcher](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/gui.py#L1-L23), [AlphaPeptStats.py navigation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/AlphaPeptStats.py#L1-L26), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/README.md#L20-L23) |
| interactive result exploration | found | [results page](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/pages_/07_Results.py#L30-L57), [ResultComponent widgets](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/result.py#L95-L141), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/functions.rst#L14-L15) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| — | none |

# Details

## 1. UI-REP-EXPORT: settings recorded with results, but not rerunnable without the interface

The criterion asks that settings chosen in the interface are recorded with the results and can be rerun without the interface. The first half is met; the second is not.

**Settings are recorded with results.** When an analysis is saved it is stored in the session state together with its `method` and `parameters` (`_save_analysis_to_session_state`), and the results page prints the parameters used. The GUI additionally offers a "Download analysis info as .csv" button that writes the analysis parameters and, for plots, the preprocessing information to a CSV.

- [analysis_helper.py `_save_analysis_to_session_state`](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis_helper.py#L237-L252)
- [analysis_helper.py `_show_button_download_analysis_and_preprocessing_info`](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis_helper.py#L210-L234)
- [results page displays parameters](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/pages_/07_Results.py#L30-L38)

**No path to rerun without the interface.** The only persistence mechanism is a session file written with `cloudpickle` (`SessionManager.save`/`load`), which stores the GUI session state (dataset, workflow, saved analyses) and is intended to be reloaded back into the GUI, not executed headlessly. The "analysis info" download is a CSV of parameter values, not a runnable configuration or script, and no documentation describes how to run a saved session or the recorded parameters outside the GUI. The README frames the alternative to the GUI as using the package as a Python library, but there is no mechanism that turns the interface's recorded settings into such a run.

- [session_manager.py save/load (cloudpickle)](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/session_manager.py#L80-L107)
- [save-session button in the sidebar](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/ui_helper.py#L15-L31)
- [README: Python-library alternative, no GUI-config export](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/README.md#L77-L78)

Because the criterion is met on the recording half but not on the "rerun without the interface" half, and no partial verdict exists, it is marked ✗.

# Defects noticed

- The README instructs users to start the GUI with `alphastats gui`, but `pyproject.toml` registers the console script `alphastats` to run the GUI directly, with no `gui` subcommand.
  - [README.md](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/README.md#L67-L72)
  - [pyproject.toml](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/pyproject.toml#L50-L51)
- The Home page help text has a typo ("onm" for "on") in the save-session instruction.
  - [alphastats/gui/pages_/01_Home.py](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/pages_/01_Home.py#L59-L62)

# Not run

- The externally hosted Streamlit app (https://mannlabs-alphapeptstats-alphastatsguialphapeptstats-qyzgwd.streamlit.app/) referenced in the README was not inspected; it is outside the cloned repository.
- Nothing of the tool was installed or executed; the GUI was not run and its tests were read, not executed, so interactive behaviour was assessed from source only.
