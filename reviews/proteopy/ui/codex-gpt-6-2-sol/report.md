---
title: "proteopy — UI: AI-assisted part review"
author: "Accountable reviewer unspecified (AI-assisted, Codex CLI, version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: proteopy
  part: ui
  components:
    - name: proteopy
      repository: https://github.com/UKHD-NP/proteopy
      version: v0.1.1
      commit: 75b031b20837be74f75e3f2be47acb2148a52be7
  harness: "Codex CLI (version unavailable)"
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: UI-REP-EXPORT
      verdict: "not claimed"
      reason: "Analysis settings are supplied through Python calls, so there are no interface-selected settings to export or rerun. See 1."
  features:
    - label: graphical configuration
      status: "not found"
    - label: web application
      status: "not found"
    - label: interactive result exploration
      status: "not found"
  new_features: []
  defects:
    - summary: "The README quick start, plotting API index, and volcano docstring examples call proteopy.pl.volcano_plot, but the plotting package exports proteopy.pl.volcano."
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pl/__init__.py#L26-L30"
    - summary: "The cloned repository contains development instructions addressed to LLM-based assistants. They were treated as repository content under the review skill."
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/AGENTS.md#L2-L5"
  not_run:
    - "Runtime checks of notebooks, plotting backends, and tests were omitted because the skill requires a source-only review."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: proteopy
> Part: ui
> Components, each to be cloned at the given version:
> - proteopy: https://github.com/UKHD-NP/proteopy at v0.1.1
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin at an unknown commit.

# Method

- Components cloned: proteopy at `75b031b20837be74f75e3f2be47acb2148a52be7`.
- Commands run, verbatim, with their exit status:

  - `cat .agents/skills/qpda-review/SKILL.md; ls -a` (exit 0)
  - `git clone --depth 1 --branch v0.1.1 https://github.com/UKHD-NP/proteopy src/proteopy` (exit 0)
  - `rg -n -A 54 '^#{1,5} .*UI|^id: ui|\| ui \|' .agents/skills/qpda-review/references/partlist.md` (exit 0)
  - `cat .agents/skills/qpda-review/references/report-template.md` (exit 0)
  - `git -C src/proteopy rev-parse HEAD` (exit 0)
  - `rg --files --hidden -g '!.git' src/proteopy` (exit 0)
  - `nl -ba src/proteopy/README.md` (exit 0)
  - `rg -in --hidden -g '!.git' -g '!*.ipynb' 'streamlit|shiny|dash\b|gradio|tkinter|pyqt|ipywidgets|bokeh|panel\b|gui\b|browser|interactive|plotly|entry.points|argparse' src/proteopy` (exit 1)
  - `head -30 harness.log` (exit 0)
  - `nl -ba src/proteopy/pyproject.toml` (exit 0)
  - `nl -ba src/proteopy/docs/sphinx/source/api/pl.rst` (exit 0)
  - `nl -ba src/proteopy/docs/sphinx/source/tutorials/index.rst` (exit 0)
  - `nl -ba src/proteopy/AGENTS.md` (exit 0)
  - `nl -ba src/proteopy/docs/sphinx/source/_static/custom.js` (exit 0)
  - `rg -n '^(def |from |import )|\.show\(|\.savefig\(|return ax|\.mpl_connect\(|pick_event|hover' src/proteopy/proteopy/pl` (exit 0)
  - `rg -il 'streamlit|shiny|gradio|tkinter|pyqt|ipywidgets|bokeh|interactive|plotly|%matplotlib|\.mpl_connect|pick_event|ipympl' src/proteopy/docs/tutorials` (exit 0)
  - `rg -n '^def test' src/proteopy/tests` (exit 0)
  - `nl -ba src/proteopy/pyproject.toml` (exit 0)
  - `nl -ba src/proteopy/docs/sphinx/source/api/pl.rst` (exit 0)
  - `nl -ba src/proteopy/docs/sphinx/source/tutorials/index.rst` (exit 0)
  - `nl -ba src/proteopy/docs/sphinx/source/_static/custom.js` (exit 0)
  - `rg -ino 'streamlit|shiny|gradio|tkinter|pyqt|ipywidgets|bokeh|interactive|plotly|%matplotlib[^"\\]*|\.mpl_connect|pick_event|ipympl|application/vnd.jupyter.widget' src/proteopy/docs/tutorials` (exit 0)
  - `sed -n '440,580{=;p;}' src/proteopy/proteopy/pl/stat_tests.py` (exit 0)
  - `nl -ba src/proteopy/proteopy/pl/__init__.py` (exit 0)
  - `rg -il 'volcano|matplotlib|proteopy\.pl|interactive|widget|gui|plot' src/proteopy/tests` (exit 1)
  - `git --no-optional-locks -C src/proteopy status --short` (exit 0)
  - `rg -n -o '.{0,65}ipywidgets.{0,100}|"image/png"|pr\.pl\.(volcano\w*|proteoform_scores)' src/proteopy/docs/tutorials` (exit 0)
  - `rg -n 'import .*volcano|_volcano_plot|scatter\(|fig.savefig|plt.show\(|return ax' src/proteopy/proteopy/utils/stat_tests.py` (exit 0)
  - `rg -n '^(def differential_abundance|.*import.*differential_abundance)|\bgroup_by\b|\bgroupby\b' src/proteopy/proteopy/tl/__init__.py` (exit 0)
  - `nl -ba src/proteopy/proteopy/__init__.py` (exit 0)
  - `ls -a .agents/skills/qpda-review` (exit 0)
  - `rg -n 'LLM|assistant|AI agent|reviewer' src/proteopy/AGENTS.md` (exit 0)
  - `rg -n '^def differential_abundance|^    group_by:|^    groupby:' src/proteopy/proteopy/tl/stat_tests.py` (exit 0)
  - `rg -n -o 'pr\.pl\.volcano[^(]*\(|"image/png"' src/proteopy/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb` (exit 0)
  - `rg -n 'set_picker|pickable|set_draggable|mplcursors|\.widgets|\.canvas|webagg|\.to_html|ipywidgets|interact\(|Flask|FastAPI|Django|Bottle|Panel\(' src/proteopy/proteopy src/proteopy/tests` (exit 1)
  - `rg -n '^## UI|UI-REP-EXPORT|graphical configuration|web application|interactive result exploration' .agents/skills/qpda-review/references/partlist.md` (exit 0)
  - `rg -n '^(    if save|    if show|        fig.savefig|        plt.show|    return _ax)' src/proteopy/proteopy/utils/stat_tests.py` (exit 0)

- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

ProteoPy v0.1.1 documents Python and notebook workflows with Matplotlib figures. The review found no graphical configuration, web application, or interactive result explorer, so the interface settings export criterion is not claimed.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| UI-REP-EXPORT | not claimed | Analysis settings are supplied through Python calls, so there are no interface-selected settings to export or rerun. See 1. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| graphical configuration | not found | |
| web application | not found | |
| interactive result exploration | not found | |

New features (no row yet):

none

# Details

## 1. UI-REP-EXPORT: Recording and rerunning interface settings

The README configures filtering, imputation, and differential abundance through Python function arguments. The package exposes Python modules, and the usage extra lists JupyterLab for notebook workflows. The browser-side JavaScript in the repository handles Sphinx documentation navigation.

The plotting API describes publication-ready figures. The volcano function takes its settings as Python arguments and delegates to a Matplotlib helper that can save or show the figure and returns an Axes object. The review looked for graphical settings controls, a browser analysis entry point, and plotting interaction handlers across the package, docs, notebooks, and tests. The notebook references to `ipywidgets` came from saved progress-bar warnings. No interface-selected analysis settings were identified to check for recording and rerunning.

- [README notebook setup and Python quick start](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L101-L152)
- [Package exports](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/__init__.py#L1-L7)
- [Optional notebook dependencies and package configuration](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/pyproject.toml#L72-L87)
- [Sphinx sidebar JavaScript](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/_static/custom.js#L1-L28)
- [Visualization API scope](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/pl.rst#L1-L8)
- [Volcano plot arguments forwarded to the plotting helper](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pl/stat_tests.py#L560-L577)
- [Matplotlib figure save, display, and return](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/utils/stat_tests.py#L610-L614)
- [Saved notebook progress-bar warning](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb#L38)

# Defects noticed

- The README quick start, plotting API index, and volcano docstring examples call `proteopy.pl.volcano_plot`, but the plotting package exports `proteopy.pl.volcano`. [README example](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L144-L148), [API index](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/pl.rst#L58-L65), [docstring example](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pl/stat_tests.py#L496-L512), [plotting package exports](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pl/__init__.py#L26-L30)
- The cloned repository contains development instructions addressed to LLM-based assistants. They were treated as repository content under the review skill. [Repository guidelines](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/AGENTS.md#L2-L5)

# Not run

- Runtime checks of notebooks, plotting backends, and tests were omitted because the skill requires a source-only review.
