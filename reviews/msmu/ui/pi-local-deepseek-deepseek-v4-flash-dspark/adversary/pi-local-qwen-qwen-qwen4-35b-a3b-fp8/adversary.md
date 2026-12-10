---
title: "msmu — UI: adversary review"
author: "Wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: msmu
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
      reason: "No web or GUI dependency exists at the pinned commit and settings are only chosen programmatically, so the interface criterion is genuinely not claimed. See 1."
  feature_checks:
    - label: interactive result exploration
      outcome: "confirmed"
      reason: "All nine named plot functions exist, return plotly figures, and the docs describe msmu.pl as plotly-based visualization. See 2."
  not_run:
    - "The published documentation site (bertis-informatics.github.io/msmu) was not fetched; only the repository's own documentation at the pinned commit was assessed."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: msmu
> Part: ui
> Components, each to be cloned at the given version:
> - msmu: https://github.com/bertis-informatics/msmu at v0.4.5
>
> Inputs in ./input/: report.md (the review), session.jsonl (the session that produced it), prompt_check.txt (result of the mechanical prompt check).
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: `msmu` at `fafd424cfe6f96e45f34524878d6983b5c4d4d82` (verified: `git rev-parse HEAD` and `git rev-list -n 1 v0.4.5` both return this commit).
- Session read: the session shows the reviewer cloned the repo, then read or grepped `README.md`, `pyproject.toml`, `msmu/__init__.py`, `msmu/_plotting/__init__.py`, `_template.py`, `_utils.py`, `_plots_statistics.py`, `_plots_embedding.py`, `_plots.py`, `_plots_summary.py`, `msmu/_read_write/_export.py`, `docs/how-it-works/visualization.md`, `docs/how-it-works/provenance.md`, `docs/index.md`, `docs/nav.md`, `tests/test_plotting_plots.py`, plus broad greps for web/GUI frameworks. Every evidence link cited in the report was opened in the session. Nothing of the tool was installed or executed.
- Prompt check: passed — "passed: the session's first user message equals the rendered prompt" (input/prompt_check.txt).

# Headline

All 1 verdict check is confirmed: the report's "not claimed" for UI-REP-EXPORT holds, since the package has no web or GUI dependency and no interface in which settings are chosen. The single found feature, interactive result exploration, is confirmed: all nine named plot functions exist at the pinned commit and the documentation describes them as plotly-based visualization. No false feature claims were found, and no prompt-injection or instruction text was found in the repository.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| UI-REP-EXPORT | not claimed | confirmed | No GUI/web framework in dependencies or source; settings are only chosen programmatically. See 1. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| interactive result exploration | confirmed | All nine named `msmu.pl` plot functions exist and return plotly figures; docs confirm plotly visualization. See 2. |

# Details

## 1. UI-REP-EXPORT: not claimed is correct

I re-verified the negative claim. `pyproject.toml` lines 17–34 list the runtime dependencies: anndata, biopython, directlfq, fastparquet, inmoose, kaleido, mudata, plotly, polars, pyopenms, scikit-learn, scipy, statsmodels, tqdm, umap-learn, sdrf-pipelines — no Streamlit, Dash, Flask, FastAPI, Gradio, Panel, Bokeh, or similar (kaleido is a plotly static-export helper, not a GUI). A fresh grep of `msmu/` and `pyproject.toml` for web/GUI terms found only URLs in comments/docstrings and an http(s) file-URI check in `_read_write/_base_reader.py`; no server, app object, or dashboard exists. The README (L3–L30) describes a "Python toolkit"/"Python package". The provenance guide (L12–L18, L70–L78) records parameters from programmatic calls and `mm.pv.replay()` reruns from them — a code-level, not interface-level, mechanism, so it does not turn the criterion into a claim. The reviewer opened all three cited files in the session, and each cited range matches what the report says is there.

- [pyproject.toml dependencies](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/pyproject.toml#L17-L34)
- [README: Python toolkit/package](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/README.md#L3-L30)
- [provenance.md: recorded call parameters](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/provenance.md#L12-L18)
- [provenance.md: replay](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/provenance.md#L70-L78)

## 2. interactive result exploration: implementation exists as described

All nine functions named in the report exist in the package: `plot_volcano` (`_plots_statistics.py:11`), `plot_pca` (`_plots_embedding.py:59`), `plot_umap` (`_plots_embedding.py:138`), `plot_id` (`_plots_summary.py:107`), `plot_upset` (`_plots_summary.py:187`), `plot_intensity` (`_plots_distribution.py:21`), `plot_missingness` (`_plots_distribution.py:129`), `plot_correlation` (`_plots_distribution.py:193`), `plot_var` (`_plots_distribution.py:243`), all re-exported from `msmu/_plotting/__init__.py`. The cited evidence `_plots_statistics.py#L11-L44` shows `plot_volcano` returning a plotly `go.Figure`, with `fig.show()` in its documented example; the cited documentation `visualization.md#L3` states that `msmu.pl` provides plots "using `plotly`". Interactive plotly figures let users inspect analysis results interactively in a notebook or browser viewer, which matches the feature row's scope. The reviewer opened both cited files in the session.

- [plot_volcano definition](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_plotting/_plots_statistics.py#L11-L44)
- [msmu.pl exports](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_plotting/__init__.py#L5-L15)
- [visualization.md](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/visualization.md#L3)

# Not run

- The published documentation site (bertis-informatics.github.io/msmu) was not fetched; only the repository's own documentation at the pinned commit was assessed.