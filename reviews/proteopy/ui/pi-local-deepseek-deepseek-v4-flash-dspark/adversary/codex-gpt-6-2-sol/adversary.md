---
title: "proteopy — UI: adversary review"
author: "Codex (AI-assisted, Codex version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteopy
  part: ui
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: Codex version unavailable
  model: GPT-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: UI-REP-EXPORT
      outcome: "confirmed"
      reason: "The documented workflows offer no ProteoPy interface for choosing analysis settings, and the reviewer opened all five cited files. See 1."
  feature_checks: []
  not_run:
    - "Runtime behavior was not checked. The audit was limited to static inspection and did not install or run ProteoPy, dependencies, tests, examples, or builds."
    - "The exact Codex harness version was unavailable in the session metadata."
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

- Components cloned: proteopy at `75b031b20837be74f75e3f2be47acb2148a52be7` (tag `v0.1.1`).
- Session read: The reviewer opened the review skill, part list, and report template and listed the reference and standards directories. They cloned proteopy, checked HEAD and the tag with Git, listed the repository root and the files under `proteopy/`, `tests/`, and `docs/`, and searched across source, tests, documentation, notebooks, and packaging files with `grep`. Direct reads covered `README.md`, `pyproject.toml`, `proteopy/__init__.py`, `proteopy/pl/__init__.py`, `proteopy/pl/stats.py`, and `docs/sphinx/source/{index.rst,api/index.rst,acknowledgements.rst,tutorials/index.rst}`. Numbered reads covered the five verdict citations and `AGENTS.md`. The CLI search returned exit 2. The reviewer checked the pi environment, version, and date, wrote and reread `report.md`, attempted YAML validation in Python, validated it in Ruby, counted commit references with `grep`, and checked the clone with `git status --short`. The Python command acted only on the report and stopped at the missing YAML import.
- Prompt check: “passed: the session's first user message equals the rendered prompt”

# Headline

One verdict was confirmed and zero were disputed. There were zero false feature claims among the report entries eligible for checking. The session shows no installation or execution of ProteoPy, and the repository’s `AGENTS.md` addresses LLM-based assistants and was treated as evidence only.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| UI-REP-EXPORT | not claimed | confirmed | The documented workflows offer no ProteoPy interface for choosing analysis settings, and the reviewer opened all five cited files. See 1. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |

# Details

## 1. UI-REP-EXPORT: interface settings export

The criterion requires settings selected in an interface to be recorded with the results and usable in a rerun outside that interface. It cites no standards. The session contains successful numbered reads of all five cited ranges. The package initializer and API index agree on the exposed modules. The README and Sphinx overview describe Python analysis workflows and Scanpy integration. The packaging citation begins one line after the dependency header, but covers the dependency entries and the optional JupyterLab environment. The full packaging file declares no script entry point.

The optional environment and tutorials support running Python code in JupyterLab. The notebook references to `ipywidgets` occur in saved `tqdm` warnings. The plotting code can display Matplotlib figures, whose controls depend on the backend in use. The documentation and source searches did not identify a ProteoPy interface that lets users choose analysis settings or a documented path that records and replays such settings. The report’s claim that its searches found only selection and styling matches is too broad. The session also shows JupyterLab references and notebook warnings, which do not establish the capability in this criterion.

- [Package imports](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/__init__.py#L6-L7)
- [API modules](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/index.rst#L11-L30)
- [README library description](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L19-L23)
- [README notebook environment](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L101-L107)
- [Sphinx feature overview](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/index.rst#L30-L45)
- [Packaging and dependencies](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/pyproject.toml#L35-L81)
- [Repository guidance addressed to developers and LLM-based assistants](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/AGENTS.md#L5)

# Not run

- Runtime behavior was not checked. The audit was limited to static inspection and did not install or run ProteoPy, dependencies, tests, examples, or builds.
- The exact Codex harness version was unavailable in the session metadata.
