---
title: "msmu — UI: adversary review"
author: "Wolski (AI-assisted, pi / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: msmu
  part: ui
  reviewed_report:
    harness: Codex (version unavailable)
    model: GPT-6
  harness: pi
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: UI-REP-EXPORT
      outcome: "confirmed"
      reason: "No graphical or web interface exists in source, docs or tests; analysis settings are Python-only, so the criterion is not claimed. See 1."
  feature_checks:
    - label: interactive result exploration
      outcome: "confirmed"
      reason: "plot_pca/plot_umap build interactive Plotly figures with hover metadata and documented .show()/.write_html use at the pinned commit. See 2."
  not_run:
    - "Rendered interactivity (hover, zoom, legend toggling) was not exercised in a browser or notebook, per the skill's prohibition on running the tool."
    - "The report's Defects noticed entry was not re-judged; the adversary skill checks verdicts and features only. Its cited _utils.py#L210-L233 range was read and does show the explicit-missing-column ValueError, but no defect verdict is issued here."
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

# Method

- Components cloned: msmu at `fafd424cfe6f96e45f34524878d6983b5c4d4d82`
- Session read: Codex session (0.174.0, GPT-6). All 26 recorded commands are read-only inspection: clone of v0.4.5, `nl`/`sed`/`rg` over `docs/how-it-works/visualization.md`, `docs/how-it-works/provenance.md`, `README.md`, `pyproject.toml`, `docs/installation.md`, `msmu/__init__.py`, `msmu/_plotting/__init__.py`, `msmu/_plotting/_plots_embedding.py`, `msmu/_plotting/_plots_statistics.py`, `msmu/_plotting/_utils.py`, `msmu/_plotting/_ptypes.py`, `msmu/_core/_replay.py`, `tests/test_plotting_plots.py`, plus `git rev-parse HEAD` and `git status`. Nothing was installed or executed; no cited file was skipped. The session's commands match the report's Method list one-for-one. No prompt-injection text found in the reviewed repository.
- Prompt check: "passed: the session's first user message equals the rendered prompt"

# Headline

One verdict checked, one confirmed, none disputed. One found feature checked, one confirmed, no false claims. The review is source-traced and every cited evidence range shows what the report says it shows; my independent searches for a graphical or web interface (streamlit, shiny, gradio, dash, flask, fastapi, ipywidgets, FigureWidget, tkinter, PyQt, bokeh, panel, voila) likewise found nothing in the tool's own source, packaging or documentation.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| UI-REP-EXPORT | not claimed | confirmed | No interface-selected analysis settings exist; Python entry points and recorded-call replay are the documented design. See 1. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| interactive result exploration | confirmed | Interactive Plotly figures with hover metadata for PCA, UMAP and volcano results, with documented display/export. See 2. |

# Details

## 1. UI-REP-EXPORT: no interface-recorded settings, so "not claimed" holds

The criterion asks that settings chosen in an interface be recorded with the results and rerunnable without the interface. At the pinned commit the tool offers no such interface. `msmu/__init__.py#L49-L66` exports only `pp`, `dt`, `pl`, `tl`, `utils`, `io`, `pv` and readers — a library namespace. `docs/installation.md#L41-L52` describes running the DDA-TMT notebook in JupyterLab, i.e. notebook use. `docs/how-it-works/visualization.md#L1-L22` exposes plot options (`groupby`, `obs_column`, `colorby`, `ptype`, `template`, `pcs`, ...) as Python arguments. `docs/how-it-works/provenance.md#L1-L18` records processing calls and their parameters in `mdata.uns["_log"]`, and `msmu/_core/_replay.py#L288-L296` (replay) and `#L420-L428` (script export) rebuild work from that recorded Python-call history. `tests/test_plotting_plots.py#L19-L39` asserts plotting leaves the recorded history unchanged, confirming figures are exploration, not configuration. My own repo-wide grep for GUI/web framework names found only incidental matches ("distinguish", and `ipywidgets` inside a recorded environment dump in a tutorial script, not tool usage). The verdict "not claimed" is supported.

- [Visualization options](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/visualization.md#L1-L22)
- [Public package entry points](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/__init__.py#L49-L66)
- [Notebook use](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/installation.md#L41-L52)
- [Recorded parameters and replay](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/provenance.md#L1-L18)

## 2. interactive result exploration: real, and what the label says

`_build_embedding_plot` (`msmu/_plotting/_plots_embedding.py#L13-L56`) builds a shared Plotly scatter with a `hovertemplate` carrying observation metadata (`meta=context.obs_column`) and coordinates, and `plot_pca` (`#L59-L135`) and `plot_umap` (`#L138-L180`) return `go.Figure` objects whose docstrings (cited ranges `#L70-L95` and `#L138-L172`) state: "Call `.show()` to display or `.write_html("plot.html")` to export." The feature table's volcano citations check out too: `msmu/_plotting/_plots_statistics.py#L58-L68` builds the plot with a hover template over feature names and p-values, and `#L20-L43` documents it. This lets users interactively inspect computed PCA, UMAP and differential-expression results, matching the part-list row "Lets users interactively inspect analysis results." One nit, not disqualifying: the report's `documentation` link points at the source docstring rather than a `docs/` page, but the cited lines genuinely document the feature.

- [Shared embedding plot with hover metadata](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_plotting/_plots_embedding.py#L13-L56)
- [plot_pca docstring: display and export](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_plotting/_plots_embedding.py#L70-L95)
- [Volcano plot construction](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_plotting/_plots_statistics.py#L58-L68)

# Not run

- Rendered interactivity (hover, zoom, legend toggling) was not exercised in a browser or notebook, per the skill's prohibition on running the tool.
- The report's Defects noticed entry was not re-judged; the adversary skill checks verdicts and features only. Its cited `_utils.py#L210-L233` range was read and does show the explicit-missing-column `ValueError`, but no defect verdict is issued here.