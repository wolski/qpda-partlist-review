---
title: "msmu — UI: AI-assisted part review"
author: "Wolski (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: msmu
  part: ui
  components:
    - name: msmu
      repository: https://github.com/bertis-informatics/msmu
      version: v0.4.5
      commit: fafd424cfe6f96e45f34524878d6983b5c4d4d82
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: UI-REP-EXPORT
      verdict: "not claimed"
      reason: "msmu offers no graphical or web interface; settings are chosen programmatically, so 'settings chosen in the interface' does not apply. See 1."
  features:
    - label: graphical configuration
      status: "not found"
    - label: web application
      status: "not found"
    - label: interactive result exploration
      status: "found"
      implementation: "msmu.pl plot functions returning interactive plotly figures (plot_volcano, plot_pca, plot_umap, plot_id, plot_upset, plot_correlation, plot_intensity, plot_missingness, plot_var), shown via fig.show()"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_plotting/_plots_statistics.py#L11-L44"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/visualization.md#L3"
  new_features: []
  defects: []
  not_run:
    - "The tool and its dependencies were not installed or executed; tests were read, not run, per the ground rules. All evidence is source-traced."
    - "The published documentation site (bertis-informatics.github.io/msmu) was not fetched; only the repository's own documentation at the checked-out commit was assessed."
    - "Only the single component (msmu at v0.4.5) was reviewed; no other repository or version was inspected."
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

# Skill

qpda-review, from a local plugin at `<repository>/skills/qpda-review` (the skill files as provided in the environment; no upstream repository URL was supplied).

# Method

- Components cloned: `msmu` at `fafd424cfe6f96e45f34524878d6983b5c4d4d82` (the `v0.4.5` annotated tag resolves to this commit).
- Commands run, verbatim, with their exit status:
  - `git clone --depth 1 --branch v0.4.5 https://github.com/bertis-informatics/msmu src/msmu` — exit 0
  - `git -C src/msmu rev-parse HEAD` — exit 0 (prints `fafd424cfe6f96e45f34524878d6983b5c4d4d82`)
  - `git -C src/msmu rev-list -n 1 v0.4.5` and `git -C src/msmu describe --tags HEAD` — exit 0 (both confirm the checked-out commit is `v0.4.5`)
  - Read-only inspection with `ls`, `grep`/`rg`, and `nl -ba` over the package source, the tests, and the repository documentation; no write to the cloned repository.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

`msmu` is a Python library (a package importing as `msmu`) that exposes a programmatic API; it does not provide a graphical configuration interface or a browser-based web application. Its only interactive surface is the `msmu.pl` set of plotting functions, which return interactive `plotly` figures that a user can display and explore. Consequently the two configuration/web feature rows are not found, the interactive result exploration row is found, and the single UI-REP-EXPORT criterion is not claimed because there is no graphical or web interface in which settings are chosen.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| UI-REP-EXPORT | not claimed | no graphical or web interface exists, so settings are never "chosen in the interface"; settings are recorded only from programmatic calls. See 1. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| graphical configuration | not found | |
| web application | not found | |
| interactive result exploration | found | [msmu.pl plot functions](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_plotting/_plots_statistics.py#L11-L44), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/visualization.md#L3) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| (none) | |

# Details

## 1. UI-REP-EXPORT: no graphical or web interface in which settings are chosen

`msmu` is distributed as a Python package, not as a GUI or web service. Its README describes it as a "Python toolkit" and "Python package", and the public entry points are the importable submodules (`pp`, `tl`, `pl`, `io`, `pv`, `dt`, `utils`). The package dependency list in `pyproject.toml` contains no web or GUI framework (no Streamlit, Dash, Flask, FastAPI, Gradio, Panel, Bokeh, or similar); the only interactive-visualisation dependency is `plotly`. Because there is no graphical or web interface, the criterion "settings chosen in the interface are recorded with the results and can be rerun without the interface" concerns something the tool does not do in this part.

For completeness, the tool does record processing parameters and support rerun, but only from programmatic calls: the provenance guide documents that each recorded call stores "the function and its parameters, including defaults", and that `mm.pv.replay()` reruns workflows with the recorded parameters. This is a code-level (not interface-level) reproducibility feature, so it does not make the UI criterion claimed.

- [pyproject.toml dependencies (no web/GUI framework; plotly only)](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/pyproject.toml#L17-L34)
- [README describing msmu as a Python package/toolkit](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/README.md#L3-L30)
- [Provenance guide: parameters recorded from programmatic calls, replayable](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/provenance.md#L12-L18)

# Defects noticed

none

# Not run

- The tool and its dependencies were not installed or executed; tests were read, not run, per the ground rules. All evidence is source-traced.
- The published documentation site (bertis-informatics.github.io/msmu) was not fetched; only the repository's own documentation at the checked-out commit was assessed.
- Only the single component (msmu at v0.4.5) was reviewed; no other repository or version was inspected.
