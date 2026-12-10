---
title: "alphapepttools — UI: adversary review"
author: "wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: alphapepttools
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
      reason: "The repository at the pinned commit contains no GUI, web app or interactive surface; the criterion's interface does not exist, so 'not claimed' is the right verdict. See 1."
  feature_checks: []
  not_run:
    - "The report's claimed exit codes for its grep commands were not re-verified against recorded exit statuses in the session; the commands and their absence of matches were confirmed by re-running the equivalent searches."
    - "Runtime behaviour could not be checked; the tool's code was not installed or executed (ground rules)."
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

- Components cloned: alphapepttools at `a72c02b051954b2bc63b8b3abf89d58c2fad7445` (tag `v0.5.1`)
- Session read: the session (67 lines) shows the reviewer read the qpda-review skill files, cloned the repository, read README.md, docs/index.md, docs/api.md, docs/tutorials.md, CHANGELOG.md, pyproject.toml, `src/alphapepttools/__init__.py`, `src/alphapepttools/pl/__init__.py` and `src/alphapepttools/pl/figure.py`, ran several keyword searches (streamlit/gradio/gui/interactive, argparse/click/typer/entry_points), and validated its own report YAML. Nothing of the tool was installed or executed; the only "pip install"/"pytest" strings in the session are file contents, not commands run against the tool. No prompt-injection or agent-directed text was found in the repository.
- Prompt check: passed, quoted from input/prompt_check.txt: "passed: the session's first user message equals the rendered prompt"

# Headline

All verdicts confirmed (1 of 1): the tool is a pure-Python library with static matplotlib plotting and no GUI, web app or interactive surface at the pinned commit, so the single criterion UI-REP-EXPORT is correctly "not claimed". No found features or new features exist in the report, so there are no false feature claims. The session shows the reviewer opened every cited evidence file.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| UI-REP-EXPORT | not claimed | confirmed | No interface exists at the pinned commit, so there are no interface settings to record; the criterion is not claimed. See 1. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |

No features with status "found" and no new features appear in the report, so no feature checks apply.

# Details

## 1. UI-REP-EXPORT: no interface exists, so the criterion is not claimed

I re-verified the report's evidence at commit `a72c02b`. `src/alphapepttools/__init__.py` lines 1–5 import and export exactly `data, io, metrics, pl, pp, tl` — there is no `ui`, `gui` or `app` submodule. `docs/api.md` (143 lines) documents only the sections Preprocessing, Tools, Metrics, Plotting, IO and Data, all mapping to those six modules; there is no user-interface section. `src/alphapepttools/pl/__init__.py` lines 1–23 export plotting helpers (`create_figure`, `scatter`, `barplot`, `boxplot`, `violinplot`, `volcano`, ...) returning matplotlib objects, not an interactive view. README.md lines 23–35 describe programmatic design choices, including "matplotlib _Axes_ and _Figure_ instances are used for visualization" (line 26), with no GUI, dashboard or web app. pyproject.toml lines 26–41 list runtime dependencies with no web/GUI framework (the only "scripts" entries in the file are hatch docs-build helpers at lines 106–108, not console entry points). My own keyword searches (streamlit, gradio, ipywidget, bokeh, plotly, flask, fastapi, gui, graphical, dashboard, web app, argparse, typer, console_scripts, entry_point) found no user-interface code or documentation; the few matches were "developer guide", "lexicographically" and similar false positives. Every cited file was opened by the review session (session lines 18, 21, 29, 32, 35, 47, 50). The verdict "not claimed" is supported.

- [src/alphapepttools/__init__.py](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/__init__.py#L1-L5) — package exposes only data/io/metrics/pl/pp/tl
- [docs/api.md](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/api.md#L1-L143) — API reference lists no UI module
- [src/alphapepttools/pl/__init__.py](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pl/__init__.py#L1-L23) — plotting exposes static matplotlib functions only
- [README.md](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/README.md#L23-L35) — design choices describe programmatic matplotlib plotting, no GUI/web
- [pyproject.toml](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/pyproject.toml#L26-L41) — runtime dependencies contain no web/GUI framework

# Not run

- The report's claimed exit codes for its grep commands were not re-verified against recorded exit statuses in the session; the commands and their absence of matches were confirmed by re-running the equivalent searches.
- Runtime behaviour could not be checked; the tool's code was not installed or executed (ground rules).