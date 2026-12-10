---
title: "msmu — UI: adversary review"
author: "QPDA adversary reviewer (AI-assisted, Codex version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: msmu
  part: ui
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: Codex (version unavailable)
  model: GPT-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: UI-REP-EXPORT
      outcome: "disputed"
      reason: "The cited package metadata contradicts the claim that no optional dependency groups exist. See 1."
  feature_checks: []
  not_run:
    - "Runtime behavior, plot rendering, and the tutorial notebook outputs were not verified because the skill prohibits executing the tool."
    - "The published site, package index, release artifacts, and containers were outside the local pinned-source check."
    - "The Codex harness version and exact model ID were not exposed in the session metadata available for this review."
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

- Components cloned: msmu at `fafd424cfe6f96e45f34524878d6983b5c4d4d82` (v0.4.5).
- Session read:
  - The reviewer opened the review skill, part list and report template, then listed the standards directory. The UI criterion names no standards.
  - The reviewer cloned msmu, checked HEAD and the Git log, listed the repository and package, test and tutorial directories, and read the README excerpt and `pyproject.toml`. Searches covered UI frameworks, command-line entry points, interactive plotting, replay references, application and browser terms, and plotting calls in `docs/tutorials/dda-tmt.ipynb`. The notebook read shown in the log was limited to matching lines.
  - Numbered reads covered `msmu/__init__.py`, `msmu/_provenance.py`, `msmu/_core/__init__.py`, `msmu/_core/_replay.py`, `msmu/_plotting/__init__.py`, `msmu/_plotting/_plots.py`, `msmu/_plotting/_plots_statistics.py`, `msmu/_plotting/_plots_distribution.py`, `docs/index.md`, `docs/installation.md`, `docs/nav.md`, `mkdocs.yml`, `docs/how-it-works/visualization.md`, `docs/how-it-works/provenance.md`, `tests/test_plotting_plots.py`, `tests/test_plotting_facade_boundaries.py` and `pyproject.toml`. The session shows successful reads of every cited verdict file and range.
  - The reviewer queried pi environment variables, the pi version and UTC date, wrote `report.md`, attempted to parse its YAML with Python, then checked report fields, file metadata and Git status. The YAML attempt printed `no yaml module`. The CLI search hit was in the Fulcher case-study Python script, which contains a package snapshot. The report attributes it to saved notebook output.
- Prompt check: “passed: the session's first user message equals the rendered prompt”

# Headline

The audit confirmed 0 verdicts and disputed 1 because the supporting text misstates the package metadata. There were 0 false feature claims among 0 eligible feature entries, and the session shows no installation or execution of msmu.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| UI-REP-EXPORT | not claimed | disputed | The cited package metadata contradicts the claim that no optional dependency groups exist. See 1. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |

# Details

## 1. UI-REP-EXPORT: package metadata contradicts a supporting claim

The criterion asks whether settings chosen in an interface are recorded with results and can be rerun independently of that interface. The pinned files support the underlying applicability judgment. The installation guide has users run Python cells in JupyterLab. The public API exposes Python analysis and plotting functions. The documented interactive renderer displays plots, while the analysis parameters originate in Python calls. The provenance guide limits its guarantee to supported processing calls and documents replay and script export from that history. Searches of the package, documentation and tutorials found no documented graphical analysis settings path.

The report claims that `pyproject.toml` has no optional-dependency group and cites lines 17–34, which cover runtime dependencies only. The adjacent lines 36–54 declare both `dev` and `docs` extras. The session shows the reviewer opened the full file and later read the cited range with line numbers. The extras cover development and documentation, so their presence supplies no interface for configuring analyses. The dispute concerns the inaccurate evidence statement. The report's headline also overstates logging coverage as every Python call. The cited guide specifies supported processing calls. Its API summary omits the exported `merge_mudata` function.

- [Runtime dependencies and the dev and docs extras](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/pyproject.toml#L17-L54)
- [Public Python API](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/__init__.py#L49-L66)
- [Tutorial navigation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/nav.md#L1-L12)
- [MkDocs notebook rendering configuration](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/mkdocs.yml#L51-L64)
- [JupyterLab tutorial workflow](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/installation.md#L41-L52)
- [Interactive plot renderer](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/installation.md#L86-L90)
- [Scope of recorded calls](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/provenance.md#L1-L18)
- [Replay and editable script export](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/provenance.md#L70-L89)
- [Provenance API exports](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_provenance.py#L1-L7)

# Not run

- Runtime behavior, plot rendering, and the tutorial notebook outputs were not verified because the skill prohibits executing the tool.
- The published site, package index, release artifacts, and containers were outside the local pinned-source check.
- The Codex harness version and exact model ID were not exposed in the session metadata available for this review.
