---
title: "proteobridge — UI: adversary review"
author: "qpda-adversary-review (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteobridge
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
      reason: "All three components expose only Cyclopts CLI and Python API entry points; no GUI/web code, dependency or interactive prompt exists, and no document claims interface settings are recorded. See 1."
  feature_checks: []
  not_run:
    - "The four browser tools named under \"Try it online\" (Rules viewer, Catalog viewer, APB Studio, APB Export, hosted at fgcz-ms.uzh.ch and apps-dev.bfabric.org) were not checked: their source is not among the cloned components, and the adversary rules forbid running or fetching anything beyond the three pinned repositories."
    - "The report's feature rows with status \"not found\" (graphical configuration, interactive result exploration) and \"unclear\" (web application) were not checked, per the skill: only \"found\" rows and new features are verified. The report proposes no new features, so feature_checks is empty."
    - "Nothing of the tool was installed or executed; all findings are source-traced, as in the reviewed report."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: proteobridge
> Part: ui
> Components, each to be cloned at the given version:
> - apb2: https://github.com/anndata-omics-bridge/apb2 at 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17
> - apb-fasta: https://github.com/anndata-omics-bridge/apb-fasta at 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca
> - apb-catalog: https://github.com/anndata-omics-bridge/apb-catalog at 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc
>
> Inputs in ./input/: report.md (the review), session.jsonl (the session that produced it), prompt_check.txt (result of the mechanical prompt check).
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: apb2 at 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17, apb-fasta at 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca, apb-catalog at 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc (all `git init` + `fetch --depth 1` + `checkout --detach FETCH_HEAD`, `rev-parse HEAD` matching the pins)
- Session read: the reviewed session is a pi JSONL log of 95 entries. It shows the reviewer read the qpda-review SKILL.md, partlist.md, report-template.md and the standards directory; ran the three clone commands; then only read-only inspection — `ls`, `find`, `grep -rniE` over `src/`, `sed -n`/`nl -ba` on `apb2/README.md`, `apb2/docs/index.md`, `apb2/pyproject.toml`, `apb2/src/apb2/cli/app.py`, `apb-catalog/README.md`, `apb-catalog/docs/index.md`, `apb-catalog/src/apb_catalog/cli.py`, `apb-fasta/README.md`, `apb-fasta/docs/index.md`, `apb-fasta/src/apb_fasta/cli.py`, `apb2/tests/parserV2/test_committed_samples.py` (read only), `apb-catalog/pyproject.toml`, `apb-fasta/pyproject.toml`; then wrote and YAML-checked `report.md`. No installation, no test run, no execution of tool code. Every file the report cites as evidence appears in the session as opened, and I re-opened each one myself.
- Prompt check: "passed: the session's first user message equals the rendered prompt"
- Note: all three repositories carry agent-directed instruction files (`AGENTS.md`, `CLAUDE.md`, e.g. apb2's "Verified commands" table and "Run a corpus only when the user asks for one"). These were treated as data only and were not followed.

# Headline

The single verdict, UI-REP-EXPORT = "not claimed", is confirmed: at the pinned commits the three components contain only Cyclopts CLI and Python API entry points, no GUI or web framework in any dependency group, no `.html`/`.js`/`.ts`/`.css` application code (the only stylesheet in all three trees is `apb-catalog/docs/stylesheets/extra.css`, wired in through `mkdocs.yml`), and no interactive prompt in the CLI. No false feature claims: the report marks no feature "found" and proposes no new feature, so there is nothing in `qpda.features`/`qpda.new_features` for me to refute; the "web application" row is left "unclear" by the reviewer for the external browser tools and is out of scope for this check. Nothing was disputed; the reviewed report's Method section omits a few of the non-inspection commands it ran (`pi --version`, `date`, `env`, and two YAML-parse checks of its own report), which does not affect any verdict.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| UI-REP-EXPORT | not claimed | confirmed | No interface exists in the components whose settings could be recorded and rerun without it, and no document claims such recording. See 1. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| *(none)* | — | The report records no feature as "found" and proposes no new feature; rows with status "not found" or "unclear" are not checked per the skill. |

# Details

## 1. UI-REP-EXPORT: no interface in the components, and no claim about recording interface settings

The part list gives one criterion for this part: "UI-REP-EXPORT (REP, candidate): Settings chosen in the interface are recorded with the results and can be rerun without the interface. Standards: none." For "not claimed" to hold, the components must neither offer such an interface nor document the capability.

I checked both halves at the pinned commits.

Documented interfaces. apb2's documentation presents exactly two interfaces, "Command line" and "Python", in the "Choose an interface" table at `docs/index.md` L33-L38 — the cited range shows the heading and both table rows, and `README.md` L30-L33 repeats the same split as CLI reference and Python API. apb-fasta's `docs/index.md` L34-L36 lists workflow, result-layout and "Command-line interface (cli.md) and Python API (api.md)" links, so the cited range does show CLI and API as the interfaces. Nothing in any of the three document trees describes recording settings chosen in an interface and rerunning them afterwards.

Entry points. `app = App(name="apb2", help="Rules-driven vendor-result conversion", help_on_error=True)` is at `apb2/src/apb2/cli/app.py` L17 exactly as cited; `app = App(name="apb-catalog", ...)` is at `apb-catalog/src/apb_catalog/cli.py` L20-L24 and `app = App(name="apb-fasta", ...)` at `apb-fasta/src/apb_fasta/cli.py` L15-L19, both cited ranges correct. `apb2/pyproject.toml` declares the console script `apb2 = "apb2.cli.app:main"` at L52.

Dependencies. The cited `pyproject.toml` L26-L41 dependency list is anndata, cyclopts, loguru, mudata, numpy, packaging, pandas, polars, h5py, pydantic, typing-extensions, pyarrow, pyyaml, scipy — no web or GUI framework. I also read the `[project.optional-dependencies]` (duckdb, excel) and the `dev`/`docs` dependency groups (build, deptry, grimp, import-linter, jsonschema, pytest, pyright, ruff, twine, pymdown-extensions, zensical): still no UI framework anywhere.

Code search. A file search for `*.html`, `*.js`, `*.jsx`, `*.ts`, `*.tsx`, `*.css`, `*.vue`, `*.svelte`, `*.ipynb` across all three trees returns exactly one file, `apb-catalog/docs/stylesheets/extra.css`, which `apb-catalog/mkdocs.yml` L40-L41 registers as `extra_css` for the documentation site — matching the report's claim. A grep for streamlit, gradio, dash, fastapi, flask, uvicorn, starlette, django, panel, bokeh, holoviews, hvplot, ipywidgets, jupyter, notebook, shiny, nicegui, solara, voila, tkinter, pyqt, pyside, kivy, selenium, playwright in `.py`/`.toml` hits only prose words ("requests", "dashes", "structured", "resolved_requests") and no UI code or UI test. A grep for interactive-prompt idioms (`Prompt.ask`, `rich.prompt`, `confirm(`, `questionary`, `input(`) finds no interactive CLI question either, so even an interactive terminal interface is absent.

The external browser tools. `apb2/README.md` L23-L28 (the cited range for the "web application" row) and `apb2/docs/index.md` L15-L20 list Rules viewer, Catalog viewer, APB Studio and APB Export, with APB Export described as "convert a vendor table for a downstream tool in the browser"; the same list appears in `apb-catalog/README.md` L10-L15 and `apb-catalog/docs/index.md` L19-L24, and `apb-catalog/docs/contributing.md` L21 says "The catalog viewer shows every set in the browser." None of these is implemented in the cloned components. The report's guess that their source lives in separate repositories is supported by documentation inside the components: `apb2/README.md` L69 links `https://github.com/anndata-omics-bridge/apb-export`, and `apb2/AGENTS.md` L17 references `../apb_studio`. Whether those tools record their settings cannot be judged from these repositories, and no claim about it appears in the components' documentation — so "not claimed" stands.

Minor observations that do not change the outcome. The report's reasoning leans partly on absence of evidence ("dependencies contain no web framework", "a search returned no UI code"); the verdict rests equally well on the documented interface lists, which is the design evidence the skill asks for. The report also cites only apb2's README for the "Try it online" list, where apb-catalog repeats it.

- [apb2 CLI application](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/cli/app.py#L17)
- [apb2 "Choose an interface" table](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/index.md#L33-L38)
- [apb2 "Try it online" list](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L23-L28)
- [apb2 dependencies](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/pyproject.toml#L26-L41)
- [apb-catalog CLI application](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/src/apb_catalog/cli.py#L20-L24)
- [apb-fasta CLI application](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/src/apb_fasta/cli.py#L15-L19)
- [apb-fasta interfaces](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/docs/index.md#L34-L36)
- [apb-catalog documentation stylesheet registered in mkdocs](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/mkdocs.yml#L40-L41)

# Not run

- The four browser tools named under "Try it online" (Rules viewer, Catalog viewer, APB Studio, APB Export) were not checked: their implementing source is not among the cloned components, they are hosted at fgcz-ms.uzh.ch and apps-dev.bfabric.org, and this check may not install, run or fetch anything outside the three pinned repositories.
- The report's feature rows "graphical configuration" and "interactive result exploration" (status "not found") and "web application" (status "unclear") were not verified, per the skill's step 5; the report proposes no new features, so `feature_checks` is empty.
- Nothing of the tool was installed or executed; no test, script or example was run, and all evidence is source-traced.