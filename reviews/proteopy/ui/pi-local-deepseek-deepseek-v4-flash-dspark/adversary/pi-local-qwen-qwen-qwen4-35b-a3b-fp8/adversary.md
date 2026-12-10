---
title: "proteopy — ui: adversary review"
author: "Wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteopy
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
      reason: "The pinned version is a pure Python library with no interface of any kind, so there is nothing to record. See 1."
  feature_checks: []
  not_run:
    - "No feature rows or new features were claimed as 'found' in the report, so there were no feature claims to check."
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

# Method

- Components cloned: proteopy at `75b031b20837be74f75e3f2be47acb2148a52be7` (detached HEAD of annotated tag `v0.1.1`)
- Session read: the session shows the reviewer cloned the repo at `v0.1.1`, resolved the tag to commit `75b031b`, then read `README.md`, `pyproject.toml`, `proteopy/__init__.py`, `proteopy/pl/__init__.py`, `proteopy/pl/stats.py` (first 80 lines), `docs/sphinx/source/index.rst`, `docs/sphinx/source/api/index.rst`, `docs/sphinx/source/acknowledgements.rst`, `docs/sphinx/source/tutorials/index.rst`, `AGENTS.md`, and ran read-only `find`/`grep`/`nl` searches over source, tests and docs. It ran no tool code and modified nothing (`git status --short` clean). Every evidence link in the report was opened by the session.
- Prompt check: "passed: the session's first user message equals the rendered prompt"

# Headline

The single verdict (UI-REP-EXPORT: not claimed) is **confirmed**; 0 disputed. No features were claimed as found and no new features were proposed, so there are no false feature claims. The session shows the reviewer never installed or executed the tool, and no instructions found in the reviewed repository were followed.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| UI-REP-EXPORT | not claimed | confirmed | No interface exists at the pinned commit; independent search also finds no UI code, framework, dependency or CLI. See 1. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |

(No feature entries with status "found" and no new features were in the report; all three feature rows are "not found", which the skill does not check.)

# Details

## 1. UI-REP-EXPORT: no interface exists at v0.1.1

I verified each cited evidence link against a fresh clone of `v0.1.1` (commit `75b031b`):

- `proteopy/__init__.py` L6–L7: imports exactly `ann, datasets, download, get, pl, pp, read, tl, utils` — no UI module. The package directory contains only these nine modules.
- `docs/sphinx/source/api/index.rst` L11–L30: the documented module table lists `read`, `pp`, `tl`, `pl`, `get`, `ann`, `datasets`, `download`, `utils` only; no UI module is documented.
- `README.md` L19–L23: describes ProteoPy as "a Python library" bringing quantitative proteomics into the AnnData ecosystem — a programmatic API.
- `docs/sphinx/source/index.rst` L30–L45: "Key features" lists import, QC, preprocessing, peptide-level analysis, differential abundance, proteoform inference, exploratory analysis and publication-ready visualisations — all library functions; "exploratory analysis via direct access to scanpy routines" is a programmatic route, not an interface.
- `pyproject.toml` L35–L81: dependencies are `adjustText, anndata, biopython, matplotlib, numpy, packaging, pandas, pyarrow, pooch, scikit-learn, scipy, seaborn, statsmodels`; no web framework, no GUI toolkit, no widget library. My own grep for `[project.scripts]`, `argparse`, `click`, `typer` in the file found nothing (exit 1), confirming the absence of console scripts and CLI parsers.
- `AGENTS.md` L5: the defect note is accurate — the file says it "serves as a reference for developers and LLM-based assistants". The session does not show the reviewer acting on any AGENTS.md instruction; it used its own skill's ground rules.

Independent searches beyond the report's: a grep for `streamlit|dash|flask|fastapi|bokeh|plotly|gradio|shiny|ipywidgets|ipympl|panel|voila|hvplot|altair|tkinter|pyqt|pyside|wxpython` across `*.py`, `*.toml`, `*.rst`, `*.md`, `*.yml` matched only matplotlib "dashes" styling in `proteopy/pl/`; a grep for `interactive|widget|hover|tooltip|on_click|register_block|Output(|interact(` across the package and docs matched only CSS hover rules in `docs/sphinx/source/_static/custom.css` (theme styling, not tool functionality). The optional `usage` extra in `pyproject.toml` includes `jupyterlab`/`ipykernel`, but that is a notebook environment the user supplies, not an interface the tool provides; the report's verdict does not depend on it.

The verdict "not claimed" is therefore supported by the design at the pinned version: there is no interface, so there are no interface settings to record.

- [proteopy/__init__.py L6-L7](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/__init__.py#L6-L7)
- [docs/sphinx/source/api/index.rst L11-L30](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/index.rst#L11-L30)
- [README.md L19-L23](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L19-L23)
- [docs/sphinx/source/index.rst L30-L45](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/index.rst#L30-L45)
- [pyproject.toml L35-L81](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/pyproject.toml#L35-L81)
- [AGENTS.md L5](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/AGENTS.md#L5-L5)

# Not run

- No feature checks were performed because the report contained no feature entries with status "found" and no new features; per the skill, "not found" entries are not checked.
- Nothing of the tool was installed or executed, in either session; no part of the UI absence was exercised at runtime.