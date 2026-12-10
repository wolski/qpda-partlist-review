---
title: "alphapepttools — UI: adversary review"
author: "Unspecified accountable reviewer (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: alphapepttools
  part: ui
  reviewed_report:
    harness: "Codex (version unavailable)"
    model: "GPT-6 (exact ID unavailable)"
  harness: "pi 1.8.0"
  model: "Qwen/Qwen4-35B-A3B-FP8"
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: UI-REP-EXPORT
      outcome: "confirmed"
      reason: "No interface exists at the pinned commit whose settings could be exported and replayed; all cited evidence links show what the report says. See 1."
  feature_checks: []
  not_run:
    - "Runtime behaviour (notebook rendering, Matplotlib backends, test execution) was not checked, since running the tool is out of scope for this adversary review."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: alphapepttools
> Part: ui
> Components, each to be cloned at the given version:
> - alphapepttools: https://github.com/MannLabs/alphapepttools at v0.5.1
>
> Inputs in ./input/: report.md (the review), session.jsonl (the session that produced it), prompt_check.txt (result of the mechanical prompt check).
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: alphapepttools at `a72c02b051954b2bc63b8b3abf89d58c2fad7445` (tag v0.5.1, HEAD matches the report's pinned commit)
- Session read: the session is Codex JSONL; it shows 9 `exec` tool calls running only: `cat` of the qpda-review skill and report, `git clone --depth 1 --branch v0.5.1`, `git rev-parse HEAD`, `git status --short`, `rg --files`, `sed -n`/`nl -ba`/`head` on partlist, README.md, pyproject.toml, docs/tutorials.md, docs/api.md, `__init__.py`, figure.py, test_figure.py, tutorial notebook excerpts, and `rg` searches for GUI/interactive frameworks (streamlit, gradio, dash, plotly, ipywidgets, flask, fastapi, tkinter, pyqt, napari, mpl_connect, ipympl, entry-points, etc.) and for tutorial API calls. Nothing was installed or executed. All commands listed in the report's Method section appear in the session; the session shows no command the report omits.
- Prompt check: "passed: the session's first user message equals the rendered prompt"

# Headline

The prompt check passed and no tool code was installed or executed in the reviewed session. The single verdict (UI-REP-EXPORT: not claimed) is confirmed: the repository at the pinned commit contains no graphical, web, or interactive interface at all, and every cited evidence link shows the claimed code. The report has no found or new features to check, and no false feature claims.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| UI-REP-EXPORT | not claimed | confirmed | No interface exists in the package or docs; all six cited evidence links verified at the pinned commit. See 1. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| (none) | | The report lists no features with status "found" and no new features; per the skill, "not found" entries are not checked. |

# Details

## 1. UI-REP-EXPORT: no interface whose settings could be exported and replayed

The criterion (partlist line 241): "Settings chosen in the interface are recorded with the results and can be rerun without the interface." A "not claimed" verdict requires that the tool offers no such interface in this part. I attacked the verdict by searching for an interface under other names: `rg -in 'streamlit|gradio|dash|flask|fastapi|django|panel|bokeh|plotly|ipywidgets|tkinter|pyqt|pyside|napari|gui'` over the whole repo hits only false positives ("Developer Guide", "GUI to run tests" in the contributing guide for pytest, "corner" in docstrings, and a UniProt accession `A0A1B0GUI1` in an example CSV). `rg` for `mpl_connect|ipympl|%matplotlib|mplcursors|widget|interactive|entry-points|gui-scripts` over `*.py`, `*.toml`, `*.md` returns nothing. The file list shows a plain Python package (`pp`, `tl`, `pl`, `io`, `metrics`, `data`) with tests and docs; `pyproject.toml` defines no GUI entry points, only hatch env scripts (the only "browser" command opens the built Sphinx docs).

Every cited evidence link was opened with line numbers at the pinned commit:

- README.md lines 21–34: design choices stating matplotlib Axes/Figure for visualization and standalone functions — as claimed.
- tutorial_01_basic_workflow.ipynb lines 896–904: `max_missing_fraction=0.25` and `apt.tl.pca(adata_25pc, n_comps=10)` as Python arguments — as claimed.
- pyproject.toml lines 104–108: `scripts.open = "python -m webbrowser -t docs/_build/html/index.html"` in the docs env — as claimed.
- figure.py lines 653–670: figure construction via `plt.subplots` returning `fig, AxisManager(axs)` — as claimed.
- figure.py lines 740–752: `fig.savefig` export — as claimed.
- tests/pl/test_figure.py lines 150–159: `test_axis_manager_reset_returns_to_start` asserting `current_i` returns to 0 after `reset()` — as claimed.

The session shows the reviewer opened every one of these files (or grepped the cited lines in the notebook), so no verdict rests on unopened evidence. The verdict is confirmed.

# Not run

- Runtime behaviour (notebook rendering, Matplotlib backend interactivity, test execution) was not checked, since running the tool is out of scope; the report likewise did not run anything.