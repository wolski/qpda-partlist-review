---
title: "proteobridge — UI: AI-assisted part review"
author: "qpda-review (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: proteobridge
  part: ui
  components:
    - name: apb2
      repository: https://github.com/anndata-omics-bridge/apb2
      version: 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17
      commit: 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17
    - name: apb-fasta
      repository: https://github.com/anndata-omics-bridge/apb-fasta
      version: 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca
      commit: 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca
    - name: apb-catalog
      repository: https://github.com/anndata-omics-bridge/apb-catalog
      version: 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc
      commit: 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: UI-REP-EXPORT
      verdict: "not claimed"
      reason: "The three components expose only CLI and Python-API entry points; no graphical or web interface exists in them whose settings could be recorded and rerun without the interface. See 1."
  features:
    - label: graphical configuration
      status: "not found"
    - label: web application
      status: "unclear"
      implementation: "external browser tools linked as \"Try it online\" (Rules viewer, Catalog viewer, APB Studio, APB Export)"
      documentation: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L23-L28"
      note: "The repository documentation lists browser-based tools (Rules viewer, Catalog viewer, APB Studio, APB Export) hosted at fgcz-ms.uzh.ch and apps-dev.bfabric.org, but none of the three cloned components contains code that implements them; their source appears to live in separate repositories not among the components, so I could not verify the implementation."
    - label: interactive result exploration
      status: "not found"
  new_features: []
  defects: []
  not_run:
    - "The web applications named under \"Try it online\" (Rules viewer, Catalog viewer, APB Studio, APB Export) could not be checked: their implementing source is not among the cloned components (apb2, apb-fasta, apb-catalog). They are hosted externally and appear to live in separate repositories."
    - "Nothing of the tool was installed or executed; all evidence is source-traced (read only), per the skill rules."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: proteobridge
> Part: ui
> Components, each to be cloned at the given version:
> - apb2: https://github.com/anndata-omics-bridge/apb2 at 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17
> - apb-fasta: https://github.com/anndata-omics-bridge/apb-fasta at 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca
> - apb-catalog: https://github.com/anndata-omics-bridge/apb-catalog at 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin at `<repository>/skills/qpda-review`.

# Method

- Components cloned: apb2 at 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17, apb-fasta at 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca, apb-catalog at 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc.
- Commands run, verbatim (all exit status 0 unless noted):
  - `git init -q src/apb2 && git -C src/apb2 fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb2 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17 && git -C src/apb2 checkout -q --detach FETCH_HEAD && git -C src/apb2 rev-parse HEAD`
  - `git init -q src/apb-fasta && git -C src/apb-fasta fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb-fasta 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca && git -C src/apb-fasta checkout -q --detach FETCH_HEAD && git -C src/apb-fasta rev-parse HEAD`
  - `git init -q src/apb-catalog && git -C src/apb-catalog fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb-catalog 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc && git -C src/apb-catalog checkout -q --detach FETCH_HEAD && git -C src/apb-catalog rev-parse HEAD`
  - read-only inspection: `find`, `grep -rniE`, `sed -n`, `nl -ba` over the source, documentation and test files.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

The part (UI: interactive, graphical or web use) is not offered by the cloned components. apb2, apb-fasta and apb-catalog each expose a Cyclopts command-line application and a Python API; their `pyproject.toml` dependencies contain no GUI or web framework, and no web/GUI code or tests exist in the three repositories. The documentation does link a set of external browser tools ("Rules viewer", "Catalog viewer", "APB Studio", "APB Export"), but their source is not among the cloned components, so the only criterion is "not claimed" and the web-application row is "unclear" rather than "found".

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| UI-REP-EXPORT | not claimed | No interface exists in the components whose settings could be recorded and rerun without it; entry points are CLI and Python API only. See 1. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| graphical configuration | not found | |
| web application | unclear | Documentation links external browser tools ([README](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L23-L28)); no implementing code is in the cloned components, and the source appears to be in separate repositories not among them, so I could not decide. |
| interactive result exploration | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| *(none)* | |

# Details

## 1. UI-REP-EXPORT: No interface in the components to record settings from

The part covers interactive, graphical or web use. Across the three cloned components I found only command-line and Python-API entry points, each built on Cyclopts (`App`), and no GUI or web framework anywhere.

apb2's console entry point is a Cyclopts application, `app = App(name="apb2", help="Rules-driven vendor-result conversion", help_on_error=True)` in `src/apb2/cli/app.py`. Its own documentation presents exactly two interfaces, "Command line" and "Python", in the "Choose an interface" table.

- [apb2 CLI application](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/cli/app.py#L17)
- [apb2 "Choose an interface" table](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/index.md#L33-L38)

apb-catalog and apb-fasta follow the same pattern: `app = App(name="apb-catalog", ...)` in `src/apb_catalog/cli.py` and `app = App(name="apb-fasta", ...)` in `src/apb_fasta/cli.py`.

- [apb-catalog CLI application](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/src/apb_catalog/cli.py#L20-L24)
- [apb-fasta CLI application](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/src/apb_fasta/cli.py#L15-L19)
- [apb-fasta interfaces](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/docs/index.md#L34-L36)

The declared dependencies of all three packages contain no web or GUI framework (no Streamlit, Gradio, Dash, FastAPI, Flask, Panel, Bokeh, Plotly, etc.). apb2's dependency list is shown in `pyproject.toml`.

- [apb2 dependencies](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/pyproject.toml#L26-L41)

A repository-wide search for web/GUI implementation files (`.html`, `.js`, `.ts`, `.jsx`, `.vue`, `.svelte`, `.css`) returned only `apb-catalog/docs/stylesheets/extra.css`, which styles the documentation site, not an application. A search for UI frameworks in the source and tests returned no UI application code or UI tests.

Because there is no graphical or web interface inside the components, there is no interface whose settings could be recorded with the results and rerun without the interface; the criterion is therefore "not claimed".

# Defects noticed

- none

# Not run

- The web applications named under "Try it online" (Rules viewer, Catalog viewer, APB Studio, APB Export) could not be checked: their implementing source is not among the cloned components (apb2, apb-fasta, apb-catalog). They are hosted at fgcz-ms.uzh.ch and apps-dev.bfabric.org and appear to live in separate repositories (for example `apb-export`, `apb-studio`), so I could not verify whether they offer graphical configuration, interactive result exploration, or the UI-REP-EXPORT capability. This is why the "web application" row is recorded as "unclear" rather than "found".
- Nothing of the tool was installed or executed; all evidence is source-traced (read only), per the skill rules.
