---
title: "alphapepttools — UI: AI-assisted part review"
author: "wolski (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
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
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: UI-REP-EXPORT
      verdict: "not claimed"
      reason: "alphapepttools offers no graphical or web interface; the only criterion is therefore not claimed. See 1."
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
    - "No code was installed or executed (ground rules); runtime behaviour of the matplotlib figures in a notebook was not verified. Verdicts rest on documentation and source reading only."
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

qpda-review, from the local plugin `<repository>/skills/qpda-review` at the checked-out skill commit (no pinned SHA provided in the prompt).

# Method

- Components cloned: alphapepttools at `a72c02b051954b2bc63b8b3abf89d58c2fad7445` (tag `v0.5.1`).
- Commands run, verbatim, with their exit status:
  - `git clone --depth 1 --branch v0.5.1 https://github.com/MannLabs/alphapepttools src/alphapepttools` — exit 0
  - `git -C src/alphapepttools rev-parse HEAD` — exit 0 (printed `a72c02b051954b2bc63b8b3abf89d58c2fad7445`)
  - `find src/alphapepttools -type f -not -path '*/.git/*' | sort` — exit 0
  - `grep -rniE "streamlit|dash|panel|gradio|gui|web app|webapp|web-application|browser|dashboard|widget|interactive|jupyter|ipywidget" ...` — exit 0 (only base64 image data and non-UI text matched)
  - `grep -rniE "console_scripts|project.scripts|entry_points|def main|argparse|click|typer" ...` — exit 1 (no matches)
  - `nl -ba docs/api.md`, `nl -ba src/alphapepttools/__init__.py`, `nl -ba src/alphapepttools/pl/__init__.py`, `nl -ba README.md`, `nl -ba pyproject.toml` — exit 0
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

The `ui` part covers interactive, graphical or web use. alphapepttools is a pure-Python library (submodules `data`, `io`, `metrics`, `pl`, `pp`, `tl`) that exposes a programming API and static matplotlib figures; neither its documentation nor its code offers a graphical configuration interface, a web application, or an interactive result-exploration interface. The single criterion, which presumes an interface whose settings can be recorded and rerun without it, is therefore not claimed, and all three feature rows are not found.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| UI-REP-EXPORT | not claimed | The tool offers no graphical or web interface, so no settings can be recorded from one. See 1. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| graphical configuration | not found | |
| web application | not found | |
| interactive result exploration | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |

# Details

## 1. UI-REP-EXPORT: no interface exists, so the criterion is not claimed

I looked for any interactive, graphical or web surface across the repository. The package top-level module exposes only `data`, `io`, `metrics`, `pl`, `pp` and `tl`, and there is no `ui`, `gui` or `app` submodule ([src/alphapepttools/__init__.py](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/__init__.py#L1-L5)). The API reference documents exactly those six modules and their functions; there is no section for a user interface ([docs/api.md](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/api.md#L1-L143)). The plotting module exposes static matplotlib functions (`create_figure`, `scatter`, `barplot`, `boxplot`, `violinplot`, `volcano`, ...) that return `Axes`/`Figure` objects, not an interactive view ([src/alphapepttools/pl/__init__.py](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pl/__init__.py#L1-L23)). The README's design choices describe programmatic matplotlib plotting — "matplotlib _Axes_ and _Figure_ instances are used for visualization" — with no mention of a GUI, dashboard or web app ([README.md](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/README.md#L23-L35)). The declared runtime dependencies include no web/GUI framework ([pyproject.toml](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/pyproject.toml#L26-L41)), and there is no `[project.scripts]` console entry point or `argparse`/`click`/`typer` CLI (grep returned no matches). Because there is no interface, the criterion "settings chosen in the interface are recorded with the results and can be rerun without the interface" concerns a capability the tool does not offer, so it is not claimed.

- [src/alphapepttools/__init__.py](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/__init__.py#L1-L5) — package exposes only data/io/metrics/pl/pp/tl
- [docs/api.md](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/api.md#L1-L143) — API reference lists no UI module
- [src/alphapepttools/pl/__init__.py](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pl/__init__.py#L1-L23) — plotting exposes static matplotlib functions only
- [README.md](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/README.md#L23-L35) — design choices describe programmatic matplotlib plotting, no GUI/web
- [pyproject.toml](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/pyproject.toml#L26-L41) — runtime dependencies contain no web/GUI framework

# Defects noticed

none

# Not run

- No code was installed or executed; nothing of the tool's runtime behaviour was verified. The verdicts are based on reading the repository's documentation, source and tests, per the skill's ground rules. Because the part is not claimed, no test for a UI surface exists to inspect; the search for UI code and docs above is what could be checked.
