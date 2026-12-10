---
title: "proteopy — UI: adversary review"
author: "QPDA review operator (AI-assisted, Codex / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteopy
  part: ui
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: Codex
  model: GPT-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: UI-REP-EXPORT
      outcome: "confirmed"
      reason: "The documented workflow supplies settings as code and claims no interface settings export. See 1."
  feature_checks:
    - label: interactive result exploration
      outcome: "false claim"
      reason: "The documented notebook calls render plots without a ProteoPy interaction layer. See 2."
  not_run:
    - "Runtime checks including notebook rendering, tests, and the Sphinx build were outside this static review."
    - "Hosted documentation and the README links targeting main were not checked. The findings cover the pinned checkout."
    - "The exact Codex harness version and model identifier were not available in the supplied session metadata."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: proteopy
> Part: ui
> Components, each to be cloned at the given version:
> - proteopy: https://github.com/UKHD-NP/proteopy at v0.1.1
>
> Inputs in ./input/: report.md (the review), session.jsonl (the session that produced it), prompt_check.txt (result of the mechanical prompt check).
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: proteopy at 75b031b20837be74f75e3f2be47acb2148a52be7 (v0.1.1).
- Session read: The reviewer opened the review skill, part list and report template, then used `git clone`, `rev-parse`, `log`, `describe`, `ls-files` and `status`. Reads and shell excerpts covered `pyproject.toml`, `README.md`, the Sphinx landing page, installation guide, API and tutorial indexes, `api/pl.rst`, `pl/__init__.py`, `pl/stats.py`, `pl/stat_tests.py`, `utils/stat_tests.py` and notebook excerpts. Searches included `HISTORY.md`, `AGENTS.md`, Sphinx news, package code, CLI markers and test references. The reviewer used Python to parse `proteodata_basics.ipynb` and the Karayel notebook as JSON, attempted to read a dangling tutorial symlink, checked harness metadata with `env`, `date` and a package manifest, wrote `report.md`, and validated its YAML and link pins with Python, Ruby and shell filters. The reported “tests were read” is unsupported as a claim that test bodies were examined. The session shows test paths being listed and searched. The missing-target and CLI searches were piped through `head`, and the recorded results do not establish the exit codes 2 and 1 listed for those pipelines.
- Prompt check: passed. “passed: the session's first user message equals the rendered prompt”

# Headline

One verdict confirmed, zero disputed, and one false feature claim. The session shows no ProteoPy installation or execution, and repository instructions addressed to LLM assistants in `AGENTS.md` were treated as review evidence.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| UI-REP-EXPORT | not claimed | confirmed | The documented workflow supplies settings as code and claims no interface settings export. See 1. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| interactive result exploration | false claim | The documented notebook calls render plots without a ProteoPy interaction layer. See 2. |

# Details

## 1. UI-REP-EXPORT: no interface settings export is claimed

The criterion asks whether settings selected in the interface are recorded with results and can be rerun without the interface. It cites no external standard. The session shows a full read of `pyproject.toml` and numbered reads covering both cited ranges. Those ranges declare the runtime and optional dependencies. The manifest has no application entry point, the README describes analysis via Python calls, and the notebook installation guide describes JupyterLab as the environment for running those calls. I searched the package, examples and documentation for GUI, application, widget and CLI entry points and found no documented interface that accepts analysis settings. The Sphinx sidebar JavaScript handles documentation navigation. Settings expressed in ordinary Python arguments support the report's “not claimed” verdict for interface settings export.

- [Runtime dependencies](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/pyproject.toml#L34-L48)
- [Optional dependencies](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/pyproject.toml#L50-L78)
- [README installation and Python workflow](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L95-L152)
- [Notebook installation documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/installation.rst#L50-L61)
- [Documentation sidebar behavior](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/_static/custom.js#L1-L40)
- [Repository guidance addressed to assistants](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/AGENTS.md#L1-L5)

## 2. interactive result exploration: notebook cells generate plots

The exports exist and the cited API description promises publication-ready visualizations. The completeness and volcano examples show users passing Python arguments to draw new views. The checked plotting paths use Matplotlib or Seaborn, and the committed notebook shows PNG output for the completeness and volcano examples. The volcano wrapper delegates to a routine that draws points and labels, optionally saves the figure, and returns Matplotlib axes. The notebook extra supplies JupyterLab, and the documented workflow relies on editing and rerunning code to change what is displayed. The UI row requires interactive inspection of analysis results. The cited workflow establishes programmatic plotting and does not establish a ProteoPy interaction layer for inspecting rendered results.

Both reported defects are supported at the pinned commit. The API reference and the volcano docstring use `proteopy.pl.volcano_plot`, while the public export is `volcano` and the helper is defined in `proteopy.utils.stat_tests`. Neither README tutorial basename exists in the pinned `docs/tutorials/` tree, and the named Sphinx symlink points to a missing notebook there. The README hyperlinks resolve against `main`, whose contents were outside this check.

- [Plotting exports](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pl/__init__.py#L1-L41)
- [API overview](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/pl.rst#L1-L8)
- [Volcano public function and documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pl/stat_tests.py#L353-L379)
- [Volcano wrapper delegation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pl/stat_tests.py#L560-L577)
- [Matplotlib volcano drawing and display](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/utils/stat_tests.py#L570-L615)
- [Completeness notebook call](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb#L474-L476)
- [Volcano notebook display and calls](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb#L1227-L1293)
- [Volcano API listing](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/pl.rst#L58-L65)
- [Volcano docstring examples](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pl/stat_tests.py#L500-L519)
- [Volcano helper definition](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/utils/stat_tests.py#L388-L392)
- [README tutorial links](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L120-L126)

# Not run

- Runtime checks including notebook rendering, tests, and the Sphinx build were outside this static review.
- Hosted documentation and the README links targeting main were not checked. The findings cover the pinned checkout.
- The exact Codex harness version and model identifier were not available in the supplied session metadata.
