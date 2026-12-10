---
title: "msmu — UI: AI-assisted part review"
author: "qpda part review (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: msmu
  part: ui
  components:
    - name: msmu
      repository: https://github.com/bertis-informatics/msmu
      version: v0.4.5
      commit: fafd424cfe6f96e45f34524878d6983b5c4d4d82
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: UI-REP-EXPORT
      verdict: "not claimed"
      reason: "The tool offers no graphical or web interface, so there are no interface-chosen settings to record; every recorded parameter comes from Python calls. See 1."
  features:
    - label: graphical configuration
      status: "not found"
    - label: web application
      status: "not found"
    - label: interactive result exploration
      status: "unclear"
      implementation: "msmu.pl plot functions returning `plotly` Figures (plot_id, plot_intensity, plot_missingness, plot_var, plot_pca, plot_umap, plot_correlation, plot_upset, plot_volcano), called e.g. `mm.pl.plot_volcano(...).show()`"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_plotting/_plots_statistics.py#L11-L68"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/visualization.md#L1-L22"
      note: "The plot functions return interactive `plotly` Figures with hover templates, and the docs tell the reader to call `.show()` or `.write_html()`, and mention switching to an interactive renderer for notebook display; but no repository page describes interactive *result exploration* as a feature, and the interactivity comes from `plotly` rather than from an interface `msmu` provides. Unclear whether this counts as the row."
  new_features: []
  defects: []
  not_run:
    - "The plots were never rendered or displayed; whether a figure is genuinely interactive at run time (renderer availability, hover behaviour) is not verified, since nothing of the tool was executed."
    - "The Jupyter tutorials were read as documentation but not executed, and their saved outputs were not validated."
    - "The published documentation site (https://bertis-informatics.github.io/msmu/) was not consulted; only documentation inside the repository at the checked-out commit was read."
    - "No package index, release-artifact or container check was performed for an interface that might exist outside this repository; only the given component was cloned."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: msmu
> Part: ui
> Components, each to be cloned at the given version:
> - msmu: https://github.com/bertis-informatics/msmu at v0.4.5
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin (`<repository>/skills/qpda-review`); no commit for the skill directory was recorded.

# Method

- Components cloned: msmu at fafd424cfe6f96e45f34524878d6983b5c4d4d82 (tag v0.4.5).
- Commands run, verbatim, with their exit status:
  - `git clone --depth 1 --branch v0.4.5 https://github.com/bertis-informatics/msmu src/msmu` — exit 0 (git noted the tag object is not itself a commit and detached HEAD at fafd424…)
  - `cd src/msmu && git rev-parse HEAD && git log -1 --format='%H %ci %d'` — exit 0
  - `cd src/msmu && ls -R | head -100` — exit 0
  - `cd src/msmu && ls -R msmu tests docs/tutorials | head -80 && cat README.md | head -80` — exit 0
  - `cd src/msmu && grep -rn -i -E "streamlit|gradio|shiny|dash|flask|fastapi|gui|tkinter|ipywidgets|jupyter|notebook|bokeh|panel|voila" --include="*.py" --include="*.toml" --include="*.md" --include="*.yml" --include="*.cfg" . | grep -v "^./docs/tutorials" | head -60` — exit 0 (no GUI/web-framework hit anywhere in `msmu/`, `pyproject.toml`, `docs/` or `mkdocs.yml`)
  - `cd src/msmu && grep -rn -E "argparse|click|typer|__main__|console_scripts|\[project.scripts\]" --include="*.py" --include="*.toml" --include="*.md" . | head -30` — exit 0 (single unrelated hit inside a saved notebook output; no CLI entry point)
  - `cd src/msmu && grep -rn -i -E "interactive|hover|zoom|select|click|tooltip" --include="*.py" --include="*.md" msmu docs | grep -v tutorials | head -40` — exit 0
  - `cd src/msmu && grep -rn -i -E "\bapp\b|dashboard|server|browser|web" CHANGELOG.md docs mkdocs.yml README.md | head -30` — exit 0 (hits only inside saved notebook outputs, i.e. embedded `plotly`/MathJax script tags, not tool features)
  - `read`/`nl -ba` on: `msmu/__init__.py`, `msmu/_provenance.py`, `msmu/_core/__init__.py`, `msmu/_core/_replay.py`, `msmu/_plotting/__init__.py`, `msmu/_plotting/_plots.py`, `msmu/_plotting/_plots_statistics.py`, `msmu/_plotting/_plots_distribution.py`, `docs/index.md`, `docs/installation.md`, `docs/nav.md`, `mkdocs.yml`, `docs/how-it-works/visualization.md`, `docs/how-it-works/provenance.md`, `tests/test_plotting_plots.py`, `tests/test_plotting_facade_boundaries.py` — all exit 0
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

`msmu` v0.4.5 is a Python library driven from code: analysis settings are Python arguments, not choices made in a graphical or web front end, and the repository contains no GUI framework, no widget layer, no server and no command-line entry point. Its only user-facing presentation layer is the `msmu.pl` plotting family, which returns interactive `plotly` figures for QC and differential-expression results, so "interactive result exploration" is at best partially represented and is recorded as unclear. The single UI criterion, UI-REP-EXPORT, is `not claimed` because there is no interface whose settings would need recording — although the tool does record every Python call's parameters in the container and can rerun them via `mm.pv.replay()`/`mm.pv.to_script()`.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| UI-REP-EXPORT | not claimed | The tool claims no graphical or web interface in this part, so there are no interface-chosen settings to record; provenance is attached to Python calls instead. See 1. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| graphical configuration | not found | |
| web application | not found | |
| interactive result exploration | unclear | [`msmu.pl` plot functions returning `plotly` Figures](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_plotting/_plots_statistics.py#L11-L68) exist and are documented as figures to `.show()` or `.write_html()`, but no page describes interactive exploration of results and the interactivity is inherited from `plotly`. |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| none | |

# Details

## 1. UI-REP-EXPORT: no interface whose settings would need recording

I searched the whole component for an interface of any kind. `pyproject.toml` lists no optional-dependency group and no runtime dependency providing a GUI, widget or web stack — the runtime set is data- and statistics-oriented, with `plotly` and `kaleido` for figures — and it declares no `[project.scripts]` or console-script entry point ([pyproject.toml#L17-L34](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/pyproject.toml#L17-L34)). A search over the package, docs and build files for `streamlit`, `gradio`, `shiny`, `dash`, `flask`, `fastapi`, `gui`, `tkinter`, `ipywidgets`, `bokeh`, `panel`, `voila` returned nothing in `msmu/`, `pyproject.toml`, `docs/` or `mkdocs.yml`; a search for `argparse`, `click`, `typer`, `__main__` or `console_scripts` likewise found no command-line entry point (the only `click`/`typer` occurrence in the repository is a package-version list inside a saved notebook output).

The public API surface confirms this: `msmu.__all__` exposes readers plus the `pp`, `dt`, `pl`, `tl`, `utils`, `io`, `pv` namespaces and nothing interface-like ([msmu/__init__.py#L49-L66](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/__init__.py#L49-L66)). The documentation's own description of use is code: the site is a MkDocs site rendered from the repository, and the tutorials are Jupyter notebooks the reader edits and runs ([docs/nav.md#L1-L12](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/nav.md#L1-L12), [mkdocs.yml#L51-L64](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/mkdocs.yml#L51-L64)); the installation guide instructs the user to open a notebook in JupyterLab and run its cells in order ([docs/installation.md#L41-L52](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/installation.md#L41-L52)).

Because the tool claims no interface in this part, UI-REP-EXPORT — settings chosen in an interface being recorded with the results and rerunnable without it — is `not claimed`. For context, the analogous guarantee is provided at the code level rather than the interface level: supported calls record the function and its parameters (including defaults), input/output references and the environment in `mdata.uns["_log"]`, and the recorded history can be rerun or exported as an editable script ([docs/how-it-works/provenance.md#L1-L18](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/provenance.md#L1-L18), [docs/how-it-works/provenance.md#L70-L89](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/provenance.md#L70-L89), [msmu/_provenance.py#L1-L7](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_provenance.py#L1-L7)). That machinery belongs to the Workflow/Transparency parts, not to an interface this tool offers, so it does not change this verdict.

- [pyproject.toml — runtime dependencies and optional groups](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/pyproject.toml#L17-L34)
- [msmu/__init__.py — public API namespaces](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/__init__.py#L49-L66)
- [docs/installation.md — use described as running notebook cells](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/installation.md#L41-L52)
- [docs/how-it-works/provenance.md — recorded parameters and replay/script export](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/provenance.md#L70-L89)

## 2. graphical configuration and web application: absent from documentation and code

For "graphical configuration" I looked for a settings surface: no widget or GUI code in `msmu/`, no configuration-file reader exposed as an interface, and no documented "configure and run" front end — the documentation consistently presents settings as function arguments in code. For "web application" I looked for any server-side component or browser-based entry point: the only browser artefact the tool can produce is a standalone HTML file written by the user from a `plotly` figure (`fig.write_html("plot.html")`), which is an exported figure rather than a tool-provided application ([msmu/_plotting/_plots_distribution.py#L47-L48](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_plotting/_plots_distribution.py#L47-L48)). The key-features list in the repository index claims ingestion, container, provenance, inference, summarization, normalisation, batch correction, QC, statistics, PTM and visualization modules, and no interface of either kind ([docs/index.md#L20-L33](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/index.md#L20-L33)). Both rows are therefore `not found`.

- [docs/index.md — key features list](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/index.md#L20-L33)
- [msmu/_plotting/_plots_distribution.py — figure returned for display or HTML export](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_plotting/_plots_distribution.py#L32-L48)

## 3. interactive result exploration: interactive plotly figures, not a documented exploration interface

The tool does offer a presentation layer for its results. `msmu.pl` exports nine plot functions ([msmu/_plotting/__init__.py#L5-L29](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_plotting/__init__.py#L5-L29)), and the Visualization guide documents them against a `MuData` object, including per-plot options such as `groupby`, `ptype`, `bins`, `pcs` and `subset` ([docs/how-it-works/visualization.md#L1-L22](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/visualization.md#L1-L22)). The functions build `plotly` figures with explicit hover templates — for example `plot_volcano` labels points with the feature, log2 fold change and p-value — and return them for the caller to display ([msmu/_plotting/_plots_statistics.py#L11-L68](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_plotting/_plots_statistics.py#L11-L68)). Tests read as evidence that these functions return populated figures without mutating the analysis state ([tests/test_plotting_plots.py#L19-L39](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_plotting_plots.py#L19-L39)).

Whether this satisfies the row is not decidable from the repository alone. On one side, the figures are interactive by construction and the installation guide explicitly contemplates interactive display, telling the reader that "switching to an interactive renderer avoids" a Chrome dependency for notebook display ([docs/installation.md#L86-L90](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/installation.md#L86-L90)); hovering a volcano point to read a feature's statistics is interactive inspection of an analysis result. On the other side, no repository page presents interactive exploration as a feature, the interactivity is a property of `plotly` rather than of anything `msmu` builds, and the figures are rendered by whatever notebook or viewer the user supplies rather than by an interface the tool provides. The row only partly matches the code, so I record it as `unclear` rather than guess.

- [msmu/_plotting/__init__.py — exported plot functions](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_plotting/__init__.py#L5-L29)
- [docs/how-it-works/visualization.md — documented plot options and examples](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/visualization.md#L1-L22)
- [msmu/_plotting/_plots_statistics.py — hover template on a DE result figure](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_plotting/_plots_statistics.py#L58-L68)
- [docs/installation.md — interactive renderer for notebook display](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/installation.md#L86-L90)
- [tests/test_plotting_plots.py — figures returned, analysis state preserved](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_plotting_plots.py#L19-L39)

# Defects noticed

- none

# Not run

- The plots were never rendered or displayed; whether a figure is genuinely interactive at run time (renderer availability, hover behaviour) is not verified, since nothing of the tool was executed.
- The Jupyter tutorials were read as documentation but not executed, and their saved outputs were not validated.
- The published documentation site (https://bertis-informatics.github.io/msmu/) was not consulted; only documentation inside the repository at the checked-out commit was read.
- No package index, release-artifact or container check was performed for an interface that might exist outside this repository; only the given component was cloned.