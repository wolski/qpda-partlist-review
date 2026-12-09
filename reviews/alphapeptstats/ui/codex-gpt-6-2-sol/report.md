---
title: "alphapeptstats — UI: AI-assisted part review"
author: "Accountable reviewer unspecified (AI-assisted, codex-cli 0.174.0 / GPT-6)"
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
  harness: codex-cli 0.174.0
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: UI-REP-EXPORT
      verdict: "✗"
      reason: "Saved results retain analysis settings, but neither the settings CSV nor the GUI session has a documented headless replay path. See 1."
  features:
    - label: "graphical configuration"
      status: "found"
      implementation: "Preprocessing → Select preprocessing steps / Run preprocessing"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/pages_/04_Preprocessing.py#L31-L51"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/preprocessing_helper.py#L178-L190"
    - label: "web application"
      status: "found"
      implementation: "Browser app / alphastats gui"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/gui.py#L1-L14"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/README.md#L20-L31"
    - label: "interactive result exploration"
      status: "found"
      implementation: "Analysis and Results → Plot, raw table, and annotated table views"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/result.py#L134-L155"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/api_reference/gui.rst#L19-L27"
  new_features:
    - label: "GUI session persistence"
      implementation: "Sidebar → Save session / Home → Load previous session"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/ui_helper.py#L15-L30"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/session_manager.py#L80-L86"
    - label: "result downloads"
      implementation: "Download result tables as CSV and figures as PDF or SVG"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis_helper.py#L154-L199"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis_helper.py#L154-L172"
    - label: "analysis settings download"
      implementation: "Download analysis info as CSV"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis_helper.py#L217-L234"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis_helper.py#L210-L216"
    - label: "external analysis result import"
      implementation: "Upload Custom Analysis → Create Custom Analysis (when LLM support is enabled)"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/pages_/08_Upload%20Custom%20Analysis.py#L89-L114"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/api_reference/gui.rst#L26-L28"
  defects:
    - summary: "The analysis-info helper describes the CSV as containing analysis and preprocessing parameters, but only the plotting-method branch adds preprocessing information."
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis_helper.py#L210-L234"
    - summary: "CLAUDE.md contains instructions addressed to a coding agent, including dependency installation and test commands. The review treated these as repository content."
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/CLAUDE.md#L1-L29"
  not_run:
    - "Live browser behavior, generated downloads, and session save/load were not exercised because the review is source-only."
    - "GUI and session tests were inspected without execution. Hosted deployment availability was not checked."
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

qpda-review, from local plugin.

# Method

- Components cloned: alphapeptstats at `cfcaf9092a3b45b701d24519ac5be031032f5b06`.
- Commands run, verbatim, with their exit status
  - `/bin/zsh -lc 'cat .agents/skills/qpda-review/SKILL.md; ls -a'` (exit 0)
  - `/bin/zsh -lc "rg -n 'id: ui' .agents/skills/qpda-review/references/partlist.yaml"` (exit 0)
  - `/bin/zsh -lc 'cat .agents/skills/qpda-review/references/report-template.md'` (exit 0)
  - `/bin/zsh -lc 'git init -q src/alphapeptstats'` (exit 0)
  - `/bin/zsh -lc "sed -n '316,365p' .agents/skills/qpda-review/references/partlist.yaml"` (exit 0)
  - `/bin/zsh -lc 'head -40 harness.log'` (exit 0)
  - `/bin/zsh -lc 'git -C src/alphapeptstats fetch -q --depth 1 https://github.com/MannLabs/alphapeptstats cfcaf9092a3b45b701d24519ac5be031032f5b06'` (exit 0)
  - `/bin/zsh -lc 'git -C src/alphapeptstats checkout -q --detach FETCH_HEAD'` (exit 0)
  - `/bin/zsh -lc 'git -C src/alphapeptstats rev-parse HEAD'` (exit 0)
  - `/bin/zsh -lc 'rg --files src/alphapeptstats'` (exit 0)
  - `/bin/zsh -lc 'codex --version'` (exit 0)
  - `/bin/zsh -lc 'nl -ba src/alphapeptstats/CLAUDE.md'` (exit 0)
  - `/bin/zsh -lc "rg -n -A 10 -B 3 'Run the app|command in the command line|SESSIONS_PATH|project.scripts' src/alphapeptstats/README.md src/alphapeptstats/pyproject.toml"` (exit 0)
  - `/bin/zsh -lc "rg -n -A 15 -B 5 'plotly_chart|def display_object' src/alphapeptstats/alphastats/gui/utils/result.py"` (exit 0)
  - `/bin/zsh -lc "rg -n 'download_button|to_excel|write_image|export|replay' src/alphapeptstats/alphastats/gui"` (exit 0)
  - `/bin/zsh -lc 'nl -ba src/alphapeptstats/alphastats/gui/utils/analysis_helper.py'` (exit 0)
  - `/bin/zsh -lc 'nl -ba src/alphapeptstats/alphastats/gui/utils/state_keys.py'` (exit 0)
  - `/bin/zsh -lc 'nl -ba src/alphapeptstats/docs/workflow_example.rst'` (exit 0)
  - `/bin/zsh -lc "rg -n 'analysis_info__|\\.cpkl|SavedAnalysisKeys|SessionManager' src/alphapeptstats/alphastats src/alphapeptstats/tests/gui"` (exit 0)
  - `/bin/zsh -lc "rg -n '"'^(def test_| *assert )'"' src/alphapeptstats/tests/gui/test_04_preprocessing.py src/alphapeptstats/tests/gui/test_analysis_helper.py"` (exit 0)
  - `/bin/zsh -lc "nl -ba 'src/alphapeptstats/alphastats/gui/pages_/08_Upload Custom Analysis.py'"` (exit 0)
  - `/bin/zsh -lc "rg -n -A 12 -B 2 'def (configure_preprocessing|run_preprocessing)' src/alphapeptstats/alphastats/gui/utils/preprocessing_helper.py"` (exit 0)
  - `/bin/zsh -lc "rg -n -A 14 -B 3 'def show_button_download_df' src/alphapeptstats/alphastats/gui/utils/ui_helper.py"` (exit 0)
  - `/bin/zsh -lc 'nl -ba src/alphapeptstats/docs/functions.rst'` (exit 0)
  - `/bin/zsh -lc 'git -C src/alphapeptstats status --short'` (exit 0)
  - `rg -n -i 'export|reproduc|rerun|download|session|interactive|streamlit|graphical' src/alphapeptstats/README.md src/alphapeptstats/docs -g '*.md' -g '*.rst'` (exit 0)
  - `rg -n 'download|export|zip|pickle|script|def ' src/alphapeptstats/alphastats/gui/utils/session_manager.py src/alphapeptstats/alphastats/gui/utils/result.py 'src/alphapeptstats/alphastats/gui/pages_/07_Results.py' src/alphapeptstats/alphastats/cli.py` (exit 0)
  - `nl -ba src/alphapeptstats/alphastats/gui/AlphaPeptStats.py` (exit 0)
  - `nl -ba src/alphapeptstats/alphastats/gui/pages_/07_Results.py` (exit 0)
  - `nl -ba src/alphapeptstats/alphastats/gui/utils/session_manager.py` (exit 0)
  - `nl -ba src/alphapeptstats/alphastats/cli.py` (exit 0)
  - `nl -ba src/alphapeptstats/alphastats/gui/gui.py` (exit 0)
  - `nl -ba src/alphapeptstats/docs/api_reference/gui.rst` (exit 0)
  - `nl -ba src/alphapeptstats/alphastats/gui/pages_/04_Preprocessing.py` (exit 0)
  - `rg -n -A 24 -B 5 'def (display_analysis_result_with_buttons|save_analysis|.*download)|download_button|SavedAnalysisKeys.PARAMETERS' src/alphapeptstats/alphastats/gui/utils/analysis_helper.py` (exit 0)
  - `rg -n -A 12 -B 4 'Save session|Load session|SessionManager' src/alphapeptstats/alphastats/gui/utils/ui_helper.py 'src/alphapeptstats/alphastats/gui/pages_/01_Home.py'` (exit 0)
  - `rg -n -A 7 -B 4 'def test_|assert' src/alphapeptstats/tests/gui/utils/test_session_manager.py src/alphapeptstats/tests/gui/test_result.py` (exit 0)
  - `rg '"exit_code":[0-9]+,"status":"completed"' harness.log` (exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

AlphaPeptStats offers a Streamlit web application with graphical preprocessing controls and interactive plot and table views. The UI records analysis settings and offers a CSV download, but the documented session and export formats do not provide a headless way to rerun the analysis.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| UI-REP-EXPORT | ✗ | Saved results retain analysis settings, but neither the settings CSV nor the GUI session has a documented headless replay path. See 1. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| graphical configuration | found | [Preprocessing → Select preprocessing steps / Run preprocessing](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/pages_/04_Preprocessing.py#L31-L51), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/preprocessing_helper.py#L178-L190) |
| web application | found | [Browser app / alphastats gui](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/gui.py#L1-L14), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/README.md#L20-L31) |
| interactive result exploration | found | [Analysis and Results → Plot, raw table, and annotated table views](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/result.py#L134-L155), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/api_reference/gui.rst#L19-L27) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| GUI session persistence | [Sidebar → Save session / Home → Load previous session](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/ui_helper.py#L15-L30) |
| result downloads | [Download result tables as CSV and figures as PDF or SVG](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis_helper.py#L154-L199) |
| analysis settings download | [Download analysis info as CSV](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis_helper.py#L217-L234) |
| external analysis result import | [Upload Custom Analysis → Create Custom Analysis (when LLM support is enabled)](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/pages_/08_Upload%20Custom%20Analysis.py#L89-L114) |

# Details

## 1. UI-REP-EXPORT: Recording and replaying interface settings

Saving an analysis stores a copy of the result with its method and parameters. The Results page displays those parameters and passes them to the download helper, which emits a separate key-value CSV. Saving the session to disk preserves the workflow, dataset and saved analyses as part of the Streamlit state, together with a package version and timestamp.

The Home page loads the snapshot back into Streamlit and displays existing results. The session test asserts restoration of saved state, and the Python documentation shows how to call individual analysis methods with manually supplied arguments. The documented entry points provide no command, script export, or Python API for reading the GUI artifacts and recomputing the saved analysis outside the interface.

- [Results page displays saved method parameters](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/pages_/07_Results.py#L30-L57)
- [Parameter CSV and saved result record](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis_helper.py#L210-L252)
- [Session keys](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/state_keys.py#L13-L21)
- [Versioned session snapshot and restoration](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/session_manager.py#L80-L143)
- [Home page session loader](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/pages_/01_Home.py#L56-L82)
- [Session restoration assertions](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/gui/utils/test_session_manager.py#L96-L119)
- [Console entry point](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/pyproject.toml#L50-L51)
- [Programmatic volcano plot example](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/functions.rst#L40-L52)

# Defects noticed

- The analysis-info helper describes the CSV as containing analysis and preprocessing parameters, but only the plotting-method branch adds preprocessing information. [Analysis-info download helper](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis_helper.py#L210-L234)
- CLAUDE.md contains instructions addressed to a coding agent, including dependency installation and test commands. The review treated these as repository content. [Repository agent instructions](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/CLAUDE.md#L1-L29)

# Not run

- Live browser behavior, generated downloads, and session save/load were not exercised because the review is source-only.
- GUI and session tests were inspected without execution. Hosted deployment availability was not checked.
