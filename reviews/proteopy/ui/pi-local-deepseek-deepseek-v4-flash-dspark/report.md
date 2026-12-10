---
title: "proteopy — UI: AI-assisted part review"
author: "AI-assisted (pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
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
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: UI-REP-EXPORT
      verdict: "not claimed"
      reason: "The tool exposes no interface at all; it is a Python library with an API, so there are no interface settings to record. See 1."
  features:
    - label: graphical configuration
      status: "not found"
    - label: web application
      status: "not found"
    - label: interactive result exploration
      status: "not found"
  new_features: []
  defects:
    - summary: "AGENTS.md addresses 'LLM-based assistants'; such instructions were not followed during this review."
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/AGENTS.md#L5-L5"
  not_run:
    - "Nothing of the tool was installed or executed; only read-only inspection was performed."
    - "The repository contains no UI entry point (no GUI, web framework, or interactive widget), so no criterion could be tested beyond confirming the part is absent."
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

qpda-review, from a local plugin at `<repository>/skills/qpda-review` (commit not recorded).

# Method

- Components cloned: proteopy at `75b031b20837be74f75e3f2be47acb2148a52be7` (the commit the annotated tag `v0.1.1` points to).
- Commands run, verbatim, with their exit status:
  - `git clone --depth 1 --branch v0.1.1 https://github.com/UKHD-NP/proteopy src/proteopy` — exit 0
  - `git rev-parse HEAD` — exit 0
  - `git cat-file -t cb12c680c17f933f0e5540ee15ce5deca3cc5ac6` — exit 0 (output: `tag`); `git rev-list -n 1 cb12c680c17f933f0e5540ee15ce5deca3cc5ac6` — exit 0 (output: `75b031b20837be74f75e3f2be47acb2148a52be7`)
  - Read-only inspection: `find`, `nl -ba`, `grep -rniE`, `sed -n` over the source, tests, docs and README.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

ProteoPy is a Python library for protein- and peptide-level proteomics analysis built on AnnData, exposing a programmatic API (`read`, `pp`, `tl`, `pl`, `get`, `ann`, `datasets`, `download`, `utils`). It offers no interface for the `ui` part: there is no graphical configuration, no web application, and no interactive result exploration. The single criterion for the part is therefore "not claimed" and all feature rows are "not found".

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| UI-REP-EXPORT | not claimed | The tool exposes no interface at all, so there are no interface settings to record. See 1. |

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

## 1. UI-REP-EXPORT: no interface exists, so nothing to record

The part `ui` covers interactive, graphical or web use. ProteoPy is described throughout its own documentation as a Python library with a programmatic API and static, publication-ready visualisations; the documented API index lists the modules `read`, `pp`, `tl`, `pl`, `get`, `ann`, `datasets`, `download`, `utils` and no UI module. The package `__init__.py` imports exactly those modules, and no other. A full-text search of the repository for web frameworks (streamlit, dash, flask, fastapi, bokeh, plotly, gradio, shiny), GUI toolkits, widget libraries and interactive backends found no UI entry point; the only matches were the word "select" used for column/category selection and static Matplotlib styling. `pyproject.toml` lists no web framework among the dependencies and no console-script entry point, and no CLI parser (argparse/click/typer) is used anywhere. Because there is no interface, there are no settings chosen in an interface, so the `UI-REP-EXPORT` criterion (settings recorded and rerunnable without the interface) is "not claimed".

- [proteopy/__init__.py: package module list](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/__init__.py#L6-L7)
- [docs/sphinx/source/api/index.rst: documented module list, no UI module](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/index.rst#L11-L30)
- [README.md: describes the package as a Python library for analysis](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L19-L23)
- [docs/sphinx/source/index.rst: key features, all library functions, no interface](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/index.rst#L30-L45)
- [pyproject.toml: dependencies contain no web framework, no console scripts](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/pyproject.toml#L35-L81)

# Defects noticed

- `AGENTS.md` is explicitly addressed to "LLM-based assistants" ("It serves as a reference for developers and LLM-based assistants to maintain consistency and quality across the repository."). Those instructions were not followed during this review, as required by the skill's ground rules; noted here rather than acted on. ([AGENTS.md#L5-L5](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/AGENTS.md#L5-L5))

# Not run

- Nothing of the tool was installed, imported or executed; no tests, scripts, examples or build were run.
- Because the repository contains no UI entry point (no GUI, web framework, or interactive widget), no interface behaviour could be inspected; the absence was confirmed from documentation, package structure, dependencies and a full-text search.
