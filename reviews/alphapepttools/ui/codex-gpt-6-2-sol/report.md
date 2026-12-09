---
title: "alphapepttools — UI: AI-assisted part review"
author: "Unspecified reviewer (AI-assisted, Codex version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: alphapepttools
  part: ui
  components:
    - name: alphapepttools
      repository: https://github.com/MannLabs/alphapepttools
      version: v0.5.1
      commit: a72c02b051954b2bc63b8b3abf89d58c2fad7445
  harness: "Codex (version unavailable)"
  model: "GPT-6 (exact ID unavailable)"
  skill: qpda-review
  verdicts:
    - criterion: UI-REP-EXPORT
      verdict: "not claimed"
      reason: "The package offers Python and notebook workflows without an analysis interface whose settings can be exported and replayed. See 1."
  features:
    - label: graphical configuration
      status: "not found"
    - label: web application
      status: "not found"
    - label: interactive result exploration
      status: "not found"
  new_features: []
  defects: []
  not_run:
    - "Tool execution, notebook rendering, and test execution were outside the source-only review. Backend-dependent Matplotlib interaction was therefore not checked."
    - "The accountable reviewer name, Codex version, and exact model ID were not available."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: alphapepttools
> Part: ui
> Components, each to be cloned at the given version:
> - alphapepttools: https://github.com/MannLabs/alphapepttools at v0.5.1
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin.

# Method

- Components cloned: alphapepttools at `a72c02b051954b2bc63b8b3abf89d58c2fad7445`.
- Commands run, verbatim, with their exit status:
  - `cat .agents/skills/qpda-review/SKILL.md; ls -a` (exit 0)
  - `git clone --depth 1 --branch v0.5.1 https://github.com/MannLabs/alphapepttools src/alphapepttools` (exit 0)
  - ``rg -n '(^#+ .*([Uu]ser [Ii]nterface| ui)|`ui`|UI-)' .agents/skills/qpda-review/references/partlist.md`` (exit 0)
  - `cat .agents/skills/qpda-review/references/report-template.md` (exit 0)
  - `git -C src/alphapepttools rev-parse HEAD` (exit 0)
  - `sed -n '230,265p' .agents/skills/qpda-review/references/partlist.md` (exit 0)
  - `rg --files src/alphapepttools` (exit 0)
  - `head -n 25 harness.log` (exit 0)
  - `nl -ba src/alphapepttools/README.md` (exit 0)
  - `nl -ba src/alphapepttools/pyproject.toml` (exit 0)
  - `nl -ba src/alphapepttools/docs/tutorials.md` (exit 0)
  - `rg -in --max-columns 240 'interactiv|plotly|widget|streamlit|gradio|dash\b|browser|\bGUI\b|mplcursors|hover|\.show\(' src/alphapepttools -g '*.py' -g '*.md' -g '*.ipynb' -g '*.toml'` (exit 0)
  - `nl -ba src/alphapepttools/tests/pl/test_figure.py` (exit 0)
  - `nl -ba src/alphapepttools/src/alphapepttools/pl/figure.py` (exit 0)
  - `nl -ba src/alphapepttools/docs/api.md` (exit 0)
  - `nl -ba src/alphapepttools/src/alphapepttools/__init__.py` (exit 0)
  - `rg -n '^(def test_| *assert|.*matplotlib.use)' src/alphapepttools/tests/pl/test_figure.py src/alphapepttools/tests/pl/test_plots.py src/alphapepttools/tests/docs/test_docs.py` (exit 0)
  - `rg -n -i 'mpl_connect|ipympl|%matplotlib|ipywidgets|plotly|bokeh|panel\.serve|streamlit|gradio|flask|fastapi|tkinter|pyqt|pyside|picker=|app\.run|gui-scripts|entry-points|dash|napari|display\(' src/alphapepttools -g '*.py' -g '*.md' -g '*.ipynb' -g '*.toml' --max-columns 180` (exit 0)
  - `rg -n 'normalize|impute|import alphapepttools' src/alphapepttools/docs/notebooks/tutorials/tutorial_01_basic_workflow.ipynb --max-columns 180` (exit 0)
  - `git -C src/alphapepttools status --short` (exit 0)
  - `sed -n '350,370p' src/alphapepttools/docs/notebooks/tutorials/tutorial_02_basic_plotting_workflow.ipynb` (exit 0)
  - `rg -n -C 5 'test_axis_manager_reset_returns_to_start|def test_label_plot|assert_text' src/alphapepttools/tests/pl/test_figure.py src/alphapepttools/tests/pl/test_plots.py` (exit 0)
  - `rg -n -C 5 'apt.pp.impute_gaussian\(adata=|apt.pl.create_figure\(' src/alphapepttools/docs/notebooks/tutorials/tutorial_01_basic_workflow.ipynb src/alphapepttools/docs/notebooks/tutorials/tutorial_02_basic_plotting_workflow.ipynb --max-columns 180` (exit 0)
  - `rg -ino 'mpl_connect|ipympl|%matplotlib|ipywidgets|plotly|bokeh|panel\.serve|streamlit|gradio|flask|fastapi|tkinter|pyqt|pyside|picker=|app\.run|gui-scripts|entry-points|\bdash\b|napari|interactiv|\bGUI\b|browser' src/alphapepttools -g '*.py' -g '*.md' -g '*.ipynb' -g '*.toml'` (exit 0)
  - `cat report.md` (exit 0)
  - `rg -n -A 9 '^def test_axis_manager_reset_returns_to_start' src/alphapepttools/tests/pl/test_figure.py` (exit 0)
- Nothing of the tool was installed or executed. Tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

alphapepttools v0.5.1 provides Python functions for analysis and Matplotlib figures, with notebooks that demonstrate both. The review found no graphical configuration, web application, or package-provided interactive result explorer, so the interface settings export criterion is **not claimed**.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| UI-REP-EXPORT | not claimed | The package offers Python and notebook workflows without an analysis interface whose settings can be exported and replayed. See 1. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| graphical configuration | not found | |
| web application | not found | |
| interactive result exploration | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| none | |

# Details

## 1. UI-REP-EXPORT: Interface settings export and replay

The README describes standalone Python analysis functions and Matplotlib figures. The basic workflow notebook supplies analysis settings as Python arguments, including a missingness threshold of 0.25 and a PCA component count of 10. The browser-opening command in the package configuration opens the generated Sphinx documentation.

The plotting API builds figures with `plt.subplots` and writes them with `fig.savefig`. The figure test checks that resetting the axes manager resets its iteration index. The reviewed sources offered no analysis interface that collects settings to save with the results and replay headlessly.

- [README design choices](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/README.md#L21-L34)
- [Python analysis settings in the basic workflow notebook](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_01_basic_workflow.ipynb#L896-L904)
- [Browser command in the documentation build configuration](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/pyproject.toml#L104-L108)
- [Matplotlib figure construction](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pl/figure.py#L653-L670)
- [Figure export implementation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pl/figure.py#L740-L752)
- [Axes manager reset test](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pl/test_figure.py#L150-L159)

# Defects noticed

- none

# Not run

- Tool execution, notebook rendering, and test execution were outside the source-only review. Backend-dependent Matplotlib interaction was therefore not checked.
- The accountable reviewer name, Codex version, and exact model ID were not available.
