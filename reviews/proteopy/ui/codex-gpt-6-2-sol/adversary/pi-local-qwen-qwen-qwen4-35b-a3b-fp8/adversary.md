---
title: "proteopy — UI: adversary review"
author: "Wolski (AI-assisted, pi / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteopy
  part: ui
  reviewed_report:
    harness: Codex CLI (version unavailable)
    model: GPT-6
  harness: "pi (unattended)"
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: UI-REP-EXPORT
      outcome: "confirmed"
      reason: "At the pinned commit the tool is a library/notebook package with no graphical or web interface, so no interface-selected settings exist to export or rerun; every cited link was opened by the session and checks out. See 1."
  feature_checks: []
  not_run:
    - "Rendered Sphinx documentation site and notebook execution outputs were not inspected, since building or executing the tool's code is prohibited; only the stored notebook sources and outputs were read."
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

- Components cloned: proteopy at `75b031b20837be74f75e3f2be47acb2148a52be7` (tag v0.1.1, verified with `git rev-parse HEAD`)
- Session read: Codex JSONL. All ten exec batches were read-only: reading the qpda-review skill and templates, `git clone --depth 1 --branch v0.1.1`, `git rev-parse HEAD`, `rg --files`, `nl`/`sed` on README.md, pyproject.toml, AGENTS.md, pl.rst, tutorials/index.rst, custom.js, pl/__init__.py, pl/stat_tests.py, utils/stat_tests.py, tl/stat_tests.py, proteopy/__init__.py; keyword sweeps for GUI/web/interactivity terms over the package, docs, notebooks, and tests; `git status --short` on the clone; and a Ruby YAML check of the report itself. Nothing was installed or executed; every command listed in the report's Method section appears in the session.
- Prompt check: "passed: the session's first user message equals the rendered prompt" (from input/prompt_check.txt)

# Headline

The single verdict (UI-REP-EXPORT: not claimed) is confirmed, and there are no found or new feature claims to check, so zero false feature claims. All eight evidence links in the report resolve to the claimed content at the pinned commit, and the session shows each was actually opened. The repository's AGENTS.md does contain text addressed to "developers and LLM-based assistants" (line 4), which the review correctly flagged and treated as inert repository content; the report's first defect is essentially right but slightly imprecise — the docstring examples use `pp.pl.volcano_plot`, not `proteopy.pl.volcano_plot`, while the exported name is indeed `volcano`.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| UI-REP-EXPORT | not claimed | confirmed | The tool at v0.1.1 offers only Python-library and Jupyter-notebook workflows with static Matplotlib output; no GUI, web app, CLI, or plot-interaction code exists in package, docs, notebooks, or tests, so no interface-selected settings are recorded or rerunnable. All cited links verified, and the session opened every one. See 1. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| (none) | — | The report lists no features with status "found" and no new features; all three feature rows are "not found", which are not checked per the skill. |

# Details

## 1. UI-REP-EXPORT: no interface, so nothing to export or rerun

The criterion (REP, candidate, no standards) requires that settings chosen in an interface be recorded with results and rerunnable without the interface. The verdict "not claimed" asserts the tool has no such interface. I tried to refute it by searching for one under other names and found none:

- The package exports plain Python modules: `from . import ann, datasets, download, get, pl, pp, read, tl, utils` (proteopy/__init__.py L7). pyproject.toml declares no `[project.scripts]` or console entry points; the `usage` extra (L72-78) lists ipykernel, jupyterlab, openpyxl, python_igraph, scanpy — notebook tooling, not an application interface.
- My own keyword sweeps over `*.py`, `*.toml`, `*.yaml`, `*.yml`, `*.cfg` for streamlit, shiny, gradio, tkinter, pyqt, pyside, ipywidgets, bokeh, panel, dash, flask, fastapi, django, argparse, entry-points, and cli found only the English word "dashed" in plotting code — no false negatives behind the reviewer's exit-1 greps.
- Sweeps over `proteopy/` and `tests/` for mpl_connect, pick_event, set_picker, mplcursors, interact(), widgets, webagg, to_html found nothing: figures are configured by Python arguments and the volcano helper only does `fig.savefig` / `plt.show()` / `return _ax` (utils/stat_tests.py L610-614).
- The only browser-side JavaScript is `docs/sphinx/source/_static/custom.js`, which handles Sphinx sidebar expand/collapse (L1-28) — documentation navigation, not analysis.
- The single `ipywidgets` mention in the karayel tutorial notebook is a stored tqdm `IProgress not found` warning on line 38, exactly as the report claims; no notebook widget state is used.
- The README quick start (L128-153) configures filtering, imputation, and differential abundance purely through function arguments (`pr.tl.differential_abundance(..., group_by="cell_type")`), confirming the report's premise that settings come from Python calls.

Every evidence link was opened in the session: `nl -ba` on README.md, proteopy/__init__.py, pyproject.toml, custom.js, pl.rst; `sed -n '440,580{=;p;}'` covering pl/stat_tests.py L560-577; targeted rgs on utils/stat_tests.py showing L610-614; and the ipynb grep that surfaces the L38 warning. I re-opened each cited range at the pinned commit and each shows what the report says. No verdict rests on the reviewer's own probes, and nothing was installed or run, so the "not claimed" verdict stands.

One minor accuracy note on the report's first defect (not a verdict): the README calls `pr.pl.volcano_plot` (L148) and the API index lists `proteopy.pl.volcano_plot` (pl.rst L64), but the volcano docstring examples call `pp.pl.volcano_plot` (pl/stat_tests.py L500, L507, L519), not `proteopy.pl.volcano_plot` as the defect summary states. The substance — that `pl/__init__.py` exports `volcano` (L28) while docs/examples use `volcano_plot` — is correct. The AGENTS.md "Repository Guidelines" file does address "developers and LLM-based assistants" (L4) and was properly treated as inert content.

- [Package exports](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/__init__.py#L1-L7)
- [Usage extra, notebook tooling](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/pyproject.toml#L72-L78)
- [Volcano helper save/show/return](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/utils/stat_tests.py#L610-L614)
- [Sphinx sidebar JavaScript](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/_static/custom.js#L1-L28)
- [Stored tqdm/ipywidgets warning at L38](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb#L38)
- [Docstring examples use pp.pl.volcano_plot](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pl/stat_tests.py#L500-L519)
- [Plotting package exports volcano](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pl/__init__.py#L26-L30)
- [AGENTS.md addresses LLM-based assistants](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/AGENTS.md#L4-L4)

# Not run

- Rendered Sphinx documentation site and notebook execution outputs were not inspected, since building or executing the tool's code is prohibited; only the stored notebook sources and outputs were read.