---
title: "alphapeptstats — UI: adversary review"
author: "adversary reviewer (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: alphapeptstats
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
      reason: "The recording half is present (analysis-info CSV, parameters on the results page, session save/load), but no supported non-GUI path re-feeds the recorded settings, and the two-group DEA records method labels ('independent t-test'/'paired t-test') that the library API does not accept (it expects 'independent'/'paired'). See 1."
  feature_checks:
    - label: graphical configuration
      outcome: "confirmed"
      reason: "Streamlit GUI launched by the `alphastats` console script (`alphastats.gui.gui:run`) with widget-based configuration pages; the evidence links show the pages, the preprocessing/analysis widgets and the README/gui.rst documentation. See 2."
    - label: web application
      outcome: "confirmed"
      reason: "`alphastats` starts a local Streamlit web app via `stcli.main`, and the README documents both the local command and a hosted browser app. See 2."
    - label: interactive result exploration
      outcome: "confirmed"
      reason: "The results page lists saved analyses with parameters, and `ResultComponent.display_object` exposes editable annotation (q-value/log2FC cutoffs, flip groups) and display options plus CSV/PDF/SVG downloads, exercised by tests/gui/test_result.py. See 2."
    - label: "session persistence (save and reload of the full GUI session)"
      outcome: "confirmed"
      reason: "A 'Save session' button calls `SessionManager.save`, a Home-page UI calls `SessionManager.load`, and the label is neutral and not covered by any existing UI row. See 3."
  not_run:
    - "The GUI was not launched and no tests were run (read-only review of the pinned commit)."
    - "The hosted Streamlit Cloud app linked from the README (external URL) was not checked; it is outside the repository."
    - "The readthedocs deployment of the documentation was not checked; only documentation files in the repository at the pinned commit were used."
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

- Components cloned: alphapeptstats at cfcaf9092a3b45b701d24519ac5be031032f5b06 (clone HEAD matches the pinned SHA)
- Session read: the review session (pi, 108 JSONL records) shows the reviewer opened the skill and its references, cloned the repo, then read the GUI entry points (`gui.py`, `AlphaPeptStats.py`, `cli.py`), the pages (`01_Home.py`, `02_Import Data.py`, `03_Data Overview.py`, `04_Preprocessing.py`, `05_Analysis.py`, `07_Results.py`), the GUI utils (`analysis.py`, `analysis_helper.py`, `result.py`, `ui_helper.py`, `session_manager.py`, `preprocessing_helper.py`, `state_keys.py`, `options.py`), `docs/Introduction.md`, `dataset.py`, `tl/differential_expression_analysis.py`, `tests/gui/test_result.py`, `docs/api_reference/gui.rst`, `README.md` and `pyproject.toml`. All read-only inspection (`ls`, `nl -ba`, `sed -n`, `grep`, `wc`, `find`); it read the notebook cells with `python3 -c "import json..."` and validated the report YAML with `python3`/`ruby` only. Nothing of the tool was installed or executed.
- Prompt check: passed, quoted from input/prompt_check.txt ("passed: the session's first user message equals the rendered prompt")

# Headline

The single verdict UI-REP-EXPORT (✗) is confirmed: the interface records its settings with the results, but the design offers no supported path to rerun those settings without the interface. All three found features (graphical configuration, web application, interactive result exploration) and the proposed new feature (session persistence) are confirmed against the pinned commit, with no false claims and no duplicates. The two defects the report lists are both present in the code as described.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| UI-REP-EXPORT | ✗ | confirmed | Recording half met, rerun half not met. See 1. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| graphical configuration | confirmed | Streamlit GUI with widget-based config pages. See 2. |
| web application | confirmed | `alphastats` starts Streamlit; README links hosted app. See 2. |
| interactive result exploration | confirmed | Results page + `display_object` widgets + downloads. See 2. |
| session persistence (save and reload of the full GUI session) | confirmed | Save/load session UI and `SessionManager`; not a duplicate. See 3. |

# Details

## 1. UI-REP-EXPORT: settings recorded, but no interface-free rerun path

I re-checked each element of the report's reasoning against the pinned commit.

- The recording half holds. `_show_button_download_analysis_and_preprocessing_info` writes the analysis parameters prefixed `analysis_parameter__` next to the result downloads ([analysis_helper.py#L210-L234](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis_helper.py#L210-L234)); `_save_analysis_to_session_state` stores method and parameters in session state ([analysis_helper.py#L237-L252](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis_helper.py#L237-L252)); the results page prints them ([07_Results.py#L36-L38](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/pages_/07_Results.py#L36-L38)); and the sidebar 'Save session' pickles the whole session with version and timestamp ([ui_helper.py#L15-L30](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/ui_helper.py#L15-L30), [session_manager.py#L80-L107](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/session_manager.py#L80-L107)).
- The rerun half does not hold. The session file can only be reloaded by the GUI itself ([01_Home.py#L56-L80](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/pages_/01_Home.py#L56-L80)), and `SessionManager` is coupled to Streamlit's `SessionStateProxy` and the GUI's `state_utils`, so it is not a library entry point. The only console script is `alphastats`, which just calls the GUI run ([pyproject.toml#L50-L51](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/pyproject.toml#L50-L51), [cli.py#L1-L6](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/cli.py#L1-L6)); there is no documented headless/batch/config-file path in the docs or README.
- The DEA label mismatch is real. The GUI records `method` as "independent t-test"/"paired t-test" ([analysis.py#L546-L570](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis.py#L546-L570)), while `DeaTestTypes` and the validation in `_extend_validation` accept only "independent"/"paired" ([differential_expression_analysis.py#L28-L32](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/tl/differential_expression_analysis.py#L28-L32), [#L360-L368](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/tl/differential_expression_analysis.py#L360-L368)); the GUI's own conversion happens only inside `_do_analysis` ([analysis.py#L575-L578](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis.py#L575-L578)) and is not recorded.
- The CSV omission for non-plotting analyses is real: `dict_to_save` includes `analysis_result.preprocessing` only when `method in PlottingOptions.get_values()`, else only `parameters_pretty` ([analysis_helper.py#L222-L228](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis_helper.py#L222-L228)).

The criterion (REP, candidate) is a conjunction: settings recorded with results AND rerunnable without the interface. The recording half is met and the rerun half is not, so ✗ is the supported verdict; there is no "partial" value in the schema. The verdict rests on the design (entry points, documentation), not on a probe or a defect, so it is in scope.

## 2. Feature notes: graphical configuration, web application, interactive result exploration

- `gui.run()` builds `["streamlit", "run", AlphaPeptStats.py, ...]` and calls `stcli.main()` ([gui.py#L1-L23](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/gui.py#L1-L23)); it is the `alphastats` console script ([pyproject.toml#L50-L51](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/pyproject.toml#L50-L51)). The README documents the GUI use, the local `alphastats gui` command and a hosted browser app ([README.md#L20-L23](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/README.md#L20-L23), [#L67-L71](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/README.md#L67-L71)).
- Configuration is widget-driven: page registration in `AlphaPeptStats.py` ([AlphaPeptStats.py#L6-L26](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/AlphaPeptStats.py#L6-L26)), preprocessing widgets in `configure_preprocessing` ([preprocessing_helper.py#L178-L257](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/preprocessing_helper.py#L178-L257)), and per-analysis widgets gathered by `AnalysisComponent` ([analysis.py#L55-L106](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis.py#L55-L106)).
- Result exploration is present: the results page lists saved analyses and calls `display_analysis_result_with_buttons` ([07_Results.py#L30-L57](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/pages_/07_Results.py#L30-L57)); `ResultComponent.display_object` honours `data_annotation_editable`/`display_editable` ([result.py#L143-L186](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/result.py#L143-L186)); `DifferentialExpressionTwoGroupsResult` exposes q-value/log2FC cutoffs and "Flip groups" ([result.py#L290-L340](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/result.py#L290-L340)); and figure/CSV downloads are wired in ([analysis_helper.py#L154-L167](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis_helper.py#L154-L167)), with a test exercising the widget path ([tests/gui/test_result.py#L53-L61](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/gui/test_result.py#L53-L61)).

The two defects the report lists were also re-verified: `has_llm_support()` unconditionally returns False ([ui_helper.py#L127-L129](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/ui_helper.py#L127-L129)) so `06_LLM.py`/`08_Upload Custom Analysis.py` are never registered ([AlphaPeptStats.py#L14-L20](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/AlphaPeptStats.py#L14-L20)) despite the GUI docs listing them ([gui.rst#L26](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/api_reference/gui.rst#L26)); and `gather_parameters_and_do_analysis` states the analysis object is "only not-None for Volcano Plot" ([analysis_helper.py#L260-L266](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis_helper.py#L260-L266)) while `VolcanoPlotAnalysis` is commented out of `ANALYSIS_OPTIONS` ([analysis.py#L606-L620](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis.py#L606-L620)). These are appropriately listed under Defects, not as verdicts or features.

## 3. New feature: session persistence

The 'Save session' sidebar control calls `SessionManager.save` ([ui_helper.py#L15-L30](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/ui_helper.py#L15-L30)), which pickles the session with version and timestamp ([session_manager.py#L80-L107](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/session_manager.py#L80-L107)); a 'Load previous session' UI on the Home page calls `SessionManager.load` ([01_Home.py#L56-L80](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/pages_/01_Home.py#L56-L80)); and the Session Manager module is documented ([gui.rst#L81-L85](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/api_reference/gui.rst#L81-L85)). The label is neutral and is not covered by any existing UI row (graphical configuration, web application, interactive result exploration), so it is a genuine new feature, not a duplicate.

# Not run

- The GUI was not launched and no tests were run (read-only review of the pinned commit).
- The hosted Streamlit Cloud app linked from the README (external URL) was not checked; it is outside the repository.
- The readthedocs deployment of the documentation was not checked; only documentation files in the repository at the pinned commit were used.
