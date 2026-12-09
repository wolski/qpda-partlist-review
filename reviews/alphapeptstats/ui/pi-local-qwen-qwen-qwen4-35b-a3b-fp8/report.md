---
title: "alphapeptstats — UI: AI-assisted part review"
author: "qpda reviewer (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-08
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
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: UI-REP-EXPORT
      verdict: "✗"
      reason: "Settings are recorded with results (analysis-info CSV, parameters on the results page, session save), but no supported path reruns them without the interface; the recorded method labels of the main DEA do not match any library API value. See 1."
  features:
    - label: graphical configuration
      status: found
      implementation: "Streamlit GUI launched via the `alphastats` console script (`alphastats.gui.gui:run`); widget-based configuration pages for import, preprocessing and analysis"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/gui.py#L1-L23, https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/AlphaPeptStats.py#L6-L26, https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/preprocessing_helper.py#L178-L257, https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis.py#L55-L106"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/README.md#L29-L32, https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/README.md#L67-L71, https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/api_reference/gui.rst#L16-L28"
    - label: web application
      status: found
      implementation: "`alphastats` console script starts a local Streamlit web app (`streamlit run` via `stcli.main`); a hosted app is additionally linked from the README"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/gui.py#L1-L23, https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/pyproject.toml#L50-L51"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/README.md#L20-L23, https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/README.md#L67-L71"
    - label: interactive result exploration
      status: found
      implementation: "Results page listing saved analyses with their parameters; `ResultComponent.display_object` with editable annotation widgets (q-value / log2FC cutoffs, flip groups), display options and volcano plot; download buttons for figures, raw and annotated CSV"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/pages_/07_Results.py#L30-L57, https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/result.py#L143-L186, https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/result.py#L290-L340, https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis_helper.py#L154-L167"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/api_reference/gui.rst#L27, https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/api_reference/gui.rst#L75-L79"
  new_features:
    - label: "session persistence (save and reload of the full GUI session)"
      implementation: "Sidebar 'Save session' button calling `SessionManager.save`; load UI on the Home page calling `SessionManager.load`"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/ui_helper.py#L15-L30, https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/session_manager.py#L80-L107, https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/pages_/01_Home.py#L56-L80"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/api_reference/gui.rst#L81-L85"
  defects:
    - summary: "The API reference documents the LLM GUI page and its helper module, but `has_llm_support()` unconditionally returns False, so those pages are never registered in this build."
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/api_reference/gui.rst#L26, https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/ui_helper.py#L127-L129, https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/AlphaPeptStats.py#L14-L20"
    - summary: "`gather_parameters_and_do_analysis` documents that the returned analysis object is 'only not-None for Volcano Plot', but the VolcanoPlotAnalysis entry is commented out of `ANALYSIS_OPTIONS`, so no registered analysis ever returns one."
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis_helper.py#L260-L266, https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis.py#L606-L620"
  not_run:
    - "The GUI was not launched and no tests were run (read-only review); behaviour was read from source and test files only."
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

# Skill

qpda-review, from https://github.com/wolski/qpda-partlist-review.git at 2c63b1af1b4dad75cfd023c2ca8f2d67ddba5f95.

# Method

- Components cloned: alphapeptstats at cfcaf9092a3b45b701d24519ac5be031032f5b06
- Commands run, verbatim, with their exit status:
  - `git init -q src/alphapeptstats && git -C src/alphapeptstats fetch -q --depth 1 https://github.com/MannLabs/alphapeptstats cfcaf9092a3b45b701d24519ac5be031032f5b06 && git -C src/alphapeptstats checkout -q --detach FETCH_HEAD && git -C src/alphapeptstats rev-parse HEAD` (0)
  - `env | grep PI_ | sort` (0)
  - `ls src/alphapeptstats`, `find src/alphapeptstats/alphastats -type f`, `ls src/alphapeptstats/tests/gui`, `wc -l ...`, `nl -ba ...`, `grep -n ...`, `sed -n ...` (all 0)
  - `python3 -c "import json; ..."` to print the markdown/code cells of `nbs/getting_started.ipynb` for reading only (0)
  - `pi --version` (0), `date -u +%F` (0), `git -C <skill dir> rev-parse HEAD` (0), `git -C <skill dir> remote get-url origin` (0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

The UI part of AlphaPeptStats is a Streamlit web application (`alphastats` console script) that offers the full workflow — import, preprocessing, analysis, results — through graphical widgets, plus session save/load and an interactive results page with annotation and display controls. All three feature rows are found. The single criterion UI-REP-EXPORT is ✗: settings are recorded alongside results (an analysis-info CSV, parameters shown on the results page, a full session file), but nothing in the design or documentation lets a user rerun the recorded settings without the interface, and for the main two-group DEA the recorded method labels ("independent t-test", "paired t-test") are not accepted by any library entry point.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| UI-REP-EXPORT | ✗ | Settings are recorded with results, but there is no supported rerun path without the interface. See 1. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| graphical configuration | found | [Streamlit GUI pages launched by `alphastats` (gui.run)](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/gui.py#L1-L23), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/README.md#L29-L32) |
| web application | found | [`streamlit run` of the app via `stcli.main`](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/gui.py#L1-L23), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/README.md#L20-L23) |
| interactive result exploration | found | [Results page + ResultComponent display widgets](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/pages_/07_Results.py#L30-L57), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/api_reference/gui.rst#L27) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| session persistence (save and reload of the full GUI session) | [Sidebar "Save session" + `SessionManager.save`/`load`](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/ui_helper.py#L15-L30) |

# Details

## 1. UI-REP-EXPORT: settings recorded, but no interface-free rerun path

The part covers interactive use, and the tool does record the settings chosen in the interface. Every analysis result comes with a "Download analysis info as .csv" button that writes the analysis parameters (prefixed `analysis_parameter__`) next to the result downloads ([analysis_helper.py#L114-L142](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis_helper.py#L114-L142), [#L210-L234](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis_helper.py#L210-L234)). Saving an analysis to the results page stores method and parameters in the session state ([#L237-L252](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis_helper.py#L237-L252)), and the results page prints them ("Parameters used for analysis: ...", [07_Results.py#L36-L38](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/pages_/07_Results.py#L36-L38)). A separate "Save session" button in the sidebar pickles the whole session state — dataset, preprocessing info, saved analyses — together with tool version and timestamp ([ui_helper.py#L15-L30](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/ui_helper.py#L15-L30), [session_manager.py#L80-L107](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/session_manager.py#L80-L107)).

What is not met is the rerun-without-the-interface half. No code or documentation provides a way to feed the recorded settings back into a non-GUI entry point: the session file can only be loaded by the GUI itself ([01_Home.py#L56-L80](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/pages_/01_Home.py#L56-L80)), and the analysis-info CSV is a flat key-value record whose keys are GUI-internal names. For the plotting/statistics analyses the recorded keys do coincide with library API arguments (e.g. `DataSet.diff_expression_analysis(group1, group2, column, method, ...)`, [dataset.py#L224-L242](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L224-L242), documented for the Python API in [README.md#L77-L78](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/README.md#L77-L78)), so a user could transcribe them by hand. But for the main new two-group DEA the GUI records `method` as "independent t-test"/"paired t-test" ([analysis.py#L546-L570](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis.py#L546-L570)), values that no library entry point accepts — the t-test class validates `test_type` against "independent"/"paired" ([tl/differential_expression_analysis.py#L28-L32](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/tl/differential_expression_analysis.py#L28-L32), [#L360-L368](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/tl/differential_expression_analysis.py#L360-L368)) and the analysis-info CSV additionally omits the preprocessing settings for all non-plotting analyses ([analysis_helper.py#L222-L228](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis_helper.py#L222-L228)). The recording half is therefore met and the rerun half is not; per the skill there is no "partial", so the verdict is ✗.

- [analysis_helper.py — download buttons next to each result](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis_helper.py#L114-L142)
- [analysis_helper.py — analysis-info CSV writer](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis_helper.py#L210-L234)
- [07_Results.py — parameters shown with each saved analysis](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/pages_/07_Results.py#L36-L38)
- [session_manager.py — session save with version and timestamp](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/session_manager.py#L80-L107)
- [analysis.py — GUI method labels for the two-group DEA](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis.py#L546-L570)
- [tl/differential_expression_analysis.py — accepted test_type values](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/tl/differential_expression_analysis.py#L360-L368)

## 2. Feature notes: graphical configuration, web application, interactive result exploration

The GUI is a Streamlit multi-page app registered as the `alphastats` console script ([pyproject.toml#L50-L51](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/pyproject.toml#L50-L51)); `gui.run()` starts it with `streamlit run` ([gui.py#L1-L23](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/gui.py#L1-L23)), and the README documents both the local command and a hosted browser app ([README.md#L20-L23](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/README.md#L20-L23)). Configuration is entirely graphical: page registration in [AlphaPeptStats.py#L6-L26](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/AlphaPeptStats.py#L6-L26), preprocessing widgets in [preprocessing_helper.py#L178-L257](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/preprocessing_helper.py#L178-L257), and per-analysis widgets gathered into a parameters dict by `AnalysisComponent` ([analysis.py#L55-L106](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis.py#L55-L106)). Result exploration happens on the results page ([07_Results.py#L30-L57](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/pages_/07_Results.py#L30-L57)) and via `ResultComponent.display_object` with editable annotation widgets ([result.py#L143-L186](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/result.py#L143-L186), [#L290-L340](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/result.py#L290-L340)), with CSV/PDF/SVG downloads ([analysis_helper.py#L154-L167](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis_helper.py#L154-L167)). The behaviour is exercised by GUI tests read but not run (e.g. [tests/gui/test_result.py#L53-L61](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/gui/test_result.py#L53-L61)). The LLM chat and custom-analysis upload pages exist in code but are never registered because `has_llm_support()` returns False ([ui_helper.py#L127-L129](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/ui_helper.py#L127-L129)); they are therefore not counted as offered features, and the mismatch with the API reference is listed under Defects noticed.

- [README.md — GUI preview and hosted app](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/README.md#L20-L23)
- [docs/api_reference/gui.rst — GUI page list](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/api_reference/gui.rst#L16-L28)
- [tests/gui/test_result.py — display-object test](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/gui/test_result.py#L53-L61)

# Defects noticed

- The API reference documents the LLM GUI page (`06_LLM.py`) and the LLM helper module, but `has_llm_support()` unconditionally returns False, so those pages are never registered in this build. [gui.rst#L26](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/api_reference/gui.rst#L26), [ui_helper.py#L127-L129](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/ui_helper.py#L127-L129), [AlphaPeptStats.py#L14-L20](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/AlphaPeptStats.py#L14-L20).
- `gather_parameters_and_do_analysis` documents that the returned analysis object is "only not-None for Volcano Plot", but `VolcanoPlotAnalysis` is commented out of `ANALYSIS_OPTIONS`, so no registered analysis can return one. [analysis_helper.py#L260-L266](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis_helper.py#L260-L266), [analysis.py#L606-L620](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis.py#L606-L620).

# Not run

- The GUI was not launched and no tests were run (read-only review); behaviour was read from source and test files only.
- The hosted Streamlit Cloud app linked from the README (external URL) was not checked; it is outside the repository.
- The readthedocs deployment of the documentation was not checked; only documentation files in the repository at the pinned commit were used.