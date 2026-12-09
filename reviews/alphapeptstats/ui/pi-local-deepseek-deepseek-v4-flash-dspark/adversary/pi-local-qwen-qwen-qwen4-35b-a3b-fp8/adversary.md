---
title: "alphapeptstats — UI: adversary review"
author: "wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: alphapeptstats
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
      reason: "Settings are recorded with results and downloadable as a parameter CSV, but no runnable export or documented headless rerun path exists at the pinned commit. See 1."
  feature_checks:
    - label: graphical configuration
      outcome: "confirmed"
      reason: "Streamlit AnalysisComponent show_widget classes exist and are driven from the analysis page; README documents the GUI. See 2."
    - label: web application
      outcome: "confirmed"
      reason: "gui.py launches streamlit run on AlphaPeptStats.py, which builds st.navigation pages; README shows the hosted app. See 3."
    - label: interactive result exploration
      outcome: "confirmed"
      reason: "ResultComponent provides display-selection, plot and annotation widgets; results page uses them; docs mention interactive plotly plots. See 4."
  not_run:
    - "The externally hosted Streamlit app referenced in the README was not inspected; it is outside the cloned repository."
    - "Nothing of the tool was installed or executed, so the features were assessed from source only, consistent with the report."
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

# Method

- Components cloned: alphapeptstats at `cfcaf9092a3b45b701d24519ac5be031032f5b06` (git rev-parse HEAD)
- Session read: the session shows a clone at the pinned commit and only read-only inspection — reads of README.md, `alphastats/gui/gui.py`, `AlphaPeptStats.py`, the pages (`01_Home.py`, `02_Import Data.py`, `04_Preprocessing.py`, `05_Analysis.py`, `07_Results.py`, `08_Upload Custom Analysis.py`), the utils (`session_manager.py`, `analysis_helper.py`, `analysis.py`, `result.py`, `ui_helper.py`, `state_keys.py`, `state_utils.py`, `upload_custom_analysis.py`), `cli.py`, `docs/Introduction.md`, `docs/functions.rst`, `docs/installation.md`, tests (`test_session_manager.py`, `test_analysis_helper.py`, `test_result.py`), `pyproject.toml`, plus `rg`/`nl`/`ls` searches for rerun/export/session/config mechanisms. No installation or execution of the tool is shown. Every file cited in the report was opened in the session.
- Prompt check: "passed: the session's first user message equals the rendered prompt"

# Headline

The single verdict (UI-REP-EXPORT ✗) is confirmed against the code and documentation at the pinned commit, and all three found features are confirmed with no false claims. Both defects listed by the report (the `alphastats gui` command mismatch and the "onm" typo) check out at the cited lines. The review session ran nothing of the tool and contains no prompt-injection-like text from the repository.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| UI-REP-EXPORT | ✗ | confirmed | Parameters are recorded and downloadable as CSV, but persistence is a cloudpickled GUI session and no runnable config or documented headless rerun exists. See 1. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| graphical configuration | confirmed | `show_widget` classes exist in `analysis.py` and drive the analysis page. See 2. |
| web application | confirmed | `gui.py` runs `streamlit run AlphaPeptStats.py`; navigation built in `AlphaPeptStats.py`. See 3. |
| interactive result exploration | confirmed | `ResultComponent` display/plot/annotation widgets used by the results page. See 4. |

# Details

## 1. UI-REP-EXPORT: recorded settings, no rerun without the interface

The criterion statement is "Settings chosen in the interface are recorded with the results and can be rerun without the interface." Every cited range checks out: `_save_analysis_to_session_state` stores result, method, parameters and id holder in `st.session_state` (L237-L252); `_show_button_download_analysis_and_preprocessing_info` writes a CSV of parameter names/values, not a runnable configuration (L210-L234); `07_Results.py` prints "Parameters used for analysis" (L30-L38); `SessionManager.save` writes the GUI session state with `cloudpickle.dump` and `load` reads it back into the GUI (L80-L107, L109 ff.); the sidebar "Save session" button calls that save path (`ui_helper.py` L15-L31); the README's alternative to the GUI is `import alphastats` as a Python library (L77-L78), with no mechanism connecting recorded settings to such a run. My own independent greps found no `yaml.dump`/`json.dump`/script-export in `alphastats/gui/` and no documentation describing rerunning a saved session headlessly. The recording half is met, the rerun half is not, so ✗ is supported. The reviewer opened all cited files; the verdict rests on the documented design and code, not on a defect.

- [_save_analysis_to_session_state](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis_helper.py#L237-L252)
- [_show_button_download_analysis_and_preprocessing_info](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis_helper.py#L210-L234)
- [results page prints parameters](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/pages_/07_Results.py#L30-L38)
- [SessionManager.save (cloudpickle)](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/session_manager.py#L80-L107)
- [save-session sidebar](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/ui_helper.py#L15-L31)
- [README library alternative](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/README.md#L77-L78)

## 2. graphical configuration

The cited range `analysis.py` L108-L180 contains `AbstractGroupCompareAnalysis.show_widget` building Streamlit selectbox/multiselect widgets and updating `self._parameters`; `DifferentialExpressionTwoGroupsAnalysis` exists at L543 with its `show_widget` at L546, as the report's implementation text names. `pages_/05_Analysis.py` L56-L86 shows the analysis-method selectbox calling `gather_parameters_and_do_analysis`, i.e. the widgets drive analysis runs. README L29-L32 lists "via a Graphical User Interface" as a usage mode. Confirmed.

- [AbstractGroupCompareAnalysis.show_widget](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis.py#L108-L180)
- [analysis page](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/pages_/05_Analysis.py#L56-L86)
- [README usage modes](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/README.md#L29-L32)

## 3. web application

`gui.py` L1-L23 sets `sys.argv` to `streamlit run <dir>/AlphaPeptStats.py` and calls `stcli.main()`; `AlphaPeptStats.py` L1-L26 builds the page list (Home, Import Data, Data Overview, Preprocessing, Analysis, optional LLM, Results, optional Upload) and runs it via `st.navigation`. README L20-L23 shows the GUI preview and a link to the hosted Streamlit app. Confirmed.

- [gui.py launcher](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/gui.py#L1-L23)
- [AlphaPeptStats.py navigation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/AlphaPeptStats.py#L1-L26)
- [README GUI preview](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/README.md#L20-L23)

## 4. interactive result exploration

`result.py` L95-L141 shows `_apply_display_options` with a "Select display" radio (raw dataframe / annotated dataframe / plot) and `_get_plot_options`/`_create_plot`/`_display_object`; `07_Results.py` L30-L57 iterates saved analyses and renders each via `display_analysis_result_with_buttons`. The docs link `functions.rst` L14-L15 only states that plotting uses interactive Plotly objects — supportive but loose, not a description of the results page itself; the implementation evidence carries the claim. The label is satisfied. Confirmed.

- [ResultComponent display options](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/result.py#L95-L141)
- [results page](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/pages_/07_Results.py#L30-L57)
- [docs/functions.rst](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/functions.rst#L14-L15)

## Defects noticed (verification)

Both defects listed by the report verify at the cited lines: README L67-L72 tells users to run `alphastats gui` while `pyproject.toml` L50-L51 registers `alphastats = "alphastats.gui.gui:run"` (and `alphastats/cli.py` `run()` just calls `alphastats.gui.gui.run()`, with no `gui` subcommand handling); `01_Home.py` L61 (within the cited L59-L62) contains "Save session' button onm the left".

# Not run

- The externally hosted Streamlit app (https://mannlabs-alphapeptstats-alphastatsguialphapeptstats-qyzgwd.streamlit.app/) was not inspected; it is outside the cloned repository.
- Nothing of the tool was installed or executed, so interactive behaviour was assessed from source only, consistent with the report's own Not run section.