---
title: "proteobridge — UI: AI-assisted part review"
author: "Wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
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
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: UI-REP-EXPORT
      verdict: "✗"
      reason: "The repositories document four hosted web apps but no interface code and no documented mechanism that records interface-chosen settings with the results or allows rerunning without the interface. See 1."
  features:
    - label: graphical configuration
      status: "unclear"
      implementation: "No graphical configuration code exists in the three components. The documentation advertises 'APB Export', a browser app that converts a vendor table for a downstream tool."
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L23-L28"
      documentation: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/index.md#L15-L20"
      note: "The documentation claims a browser-based conversion interface, but its code is hosted outside the checked-out components (the repos contain no GUI or web-framework dependency and no interface source), so what the interface lets users configure cannot be verified from these repositories."
    - label: web application
      status: "unclear"
      implementation: "No web application code exists in the three components. The documentation advertises four hosted web apps: Rules viewer, Catalog viewer, APB Studio and APB Export."
      evidence: "https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/README.md#L10-L15"
      documentation: "https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/docs/index.md#L19-L24"
      note: "The documentation claims browser-based interfaces, but the apps' source is not in the checked-out components; apb-catalog's contributing page names separate downstream implementations (apbCatalogR, apb-catalog-ts) that read bundles the repos emit. The claim could not be confirmed against code."
    - label: interactive result exploration
      status: "unclear"
      implementation: "No interactive exploration code exists in the three components. The documentation advertises hosted viewers (Rules viewer, Catalog viewer, APB Studio), and the repos contain the data producers those viewers read: a rules bundle builder and a compact JSON result sidecar."
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/scripts/build_rules_bundle.py#L1-L15"
      documentation: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/api.md#L138"
      note: "The in-repo code emits bundles and sidecars that documented viewers consume (the Makefile target says the bundle is what 'APB Studio's rules viewer reads'), but the viewer code itself lives outside the checked-out components, so interactive exploration could not be traced to implementation."
  new_features: []
  defects: []
  not_run:
    - "The four hosted web apps (Rules viewer, Catalog viewer, APB Studio, APB Export) were not inspected: their source is not part of the pinned components, so only their documentation links in the repositories could be read."
    - "Nothing was installed or executed, per the review skill; all findings are source-traced."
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

qpda-review, from local plugin at <repository>/skills/qpda-review (commit not recorded).

# Method

- Components cloned: apb2 at 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17, apb-fasta at 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca, apb-catalog at 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc
- Commands run, verbatim, with their exit status (all `git clone/fetch/checkout` and `git rev-parse` calls exited 0; `rg`/`grep` calls with no match exited 1, otherwise 0):
  - `git init -q src/apb2 && git -C src/apb2 fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb2 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17 && git -C src/apb2 checkout -q --detach FETCH_HEAD` (0)
  - `git init -q src/apb-fasta && git -C src/apb-fasta fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb-fasta 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca && git -C src/apb-fasta checkout -q --detach FETCH_HEAD` (0)
  - `git init -q src/apb-catalog && git -C src/apb-catalog fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb-catalog 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc && git -C src/apb-catalog checkout -q --detach FETCH_HEAD` (0)
  - `git -C src/apb2 rev-parse HEAD && git -C src/apb-fasta rev-parse HEAD && git -C src/apb-catalog rev-parse HEAD && ls src/apb2 src/apb-fasta src/apb-catalog` (0)
  - `grep -ril -E "shiny|streamlit|gradio|dash|web app|webapp|graphical|GUI|gui|panel|ipywidgets|jupyter|voila|bokeh" apb2 apb-fasta apb-catalog --include="*.py" --include="*.md" --include="*.toml" --include="*.yml" --include="*.yaml"` (0)
  - `grep -rn -iE "shiny|streamlit|gradio|voila|bokeh|dash|panel|flask|fastapi|django|uvicorn|starlette" apb2/pyproject.toml apb-fasta/pyproject.toml apb-catalog/pyproject.toml` (1, no match: no web/GUI dependency declared by any component)
  - `rg -l -i -w "gui|graphical|web ui|webui|web interface|user interface" apb2 apb-fasta apb-catalog -g '!skills'` (0, only vendor parameter fixtures in apb2 tests)
  - `rg -ri -l "rules viewer|catalog viewer|apb studio|apb export|fgcz-ms.uzh.ch|bfabric" apb2 apb-fasta apb-catalog` (0)
  - `rg -ri "proteobridge" .` (1, no match)
  - `rg -n -i "interactive|browser|notebook" apb2/docs apb2/README.md apb-fasta/docs apb-fasta/README.md apb-catalog/docs apb-catalog/README.md` (0)
  - `rg -rn "container_representation|apb.json|apb-export" apb2/src apb2/tests -l` (0)
  - line-numbered reads with `nl -ba` / `grep -n` of every file cited below (0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

proteobridge (the apb2 / apb-fasta / apb-catalog stack) documents four hosted web applications — a Rules viewer, a Catalog viewer, APB Studio and APB Export — but none of the three pinned components contains any interface code, GUI dependency or interactive entry point; the repos only build the data bundles and JSON sidecars those external viewers read. The part is therefore claimed by documentation alone: all three feature rows are unclear, and the sole criterion, UI-REP-EXPORT, is ✗ because nothing in the documented design records settings chosen in an interface with the results or supports rerunning without it.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| UI-REP-EXPORT | ✗ | The tool claims browser interfaces but documents no recording of interface-chosen settings with results and no rerun path without the interface. See 1. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| graphical configuration | unclear | No GUI code in any component; documentation advertises the external [APB Export browser app](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L23-L28), whose source is not in the pinned components |
| web application | unclear | No web app code in any component; documentation advertises four [hosted web apps](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/README.md#L10-L15), whose source is not in the pinned components |
| interactive result exploration | unclear | No exploration UI in any component; documentation advertises hosted viewers, and the repos contain the producers they read: the [rules bundle builder](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/scripts/build_rules_bundle.py#L1-L15) and the [JSON result sidecar](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/json_representation.py#L1-L6) |

New features (no row yet):

None. Every interface-adjacent behaviour found (hosted viewers, browser conversion) falls under the existing rows; the in-repo bundle and sidecar producers are support code for the documented external apps, not separate user-facing methods.

# Details

## 1. UI-REP-EXPORT: interface settings are not documented as recorded or rerunnable

The criterion asks whether settings chosen in the interface are recorded with the results and can be rerun without the interface. I searched all three components for any interface code, interactive entry point, or documentation of settings provenance from an interface.

What the components contain:

- No GUI or web framework. The three `pyproject.toml` files declare no web/GUI dependency (the grep for shiny/streamlit/gradio/dash/flask/fastapi/etc. matched nothing), no source file in `src/` implements an interface, and the CLI (`apb2/src/apb2/cli/`) has no interactive prompts. apb2's own "Choose an interface" table lists only Command line and Python — no GUI or web row.
- The claimed interfaces are external. All three READMEs and apb2/apb-catalog's `docs/index.md` carry an identical "Try it online" list: Rules viewer, Catalog viewer, APB Studio ("APB's corpus runs over the test vendor files") and APB Export ("convert a vendor table for a downstream tool in the browser"), all at URLs outside the repositories. apb-catalog's contributing page confirms the implementations live elsewhere: bundles are shipped to `apbCatalogR` and read by `apb-catalog-ts`.
- The in-repo code only feeds those external apps. `scripts/build_rules_bundle.py` writes "the parsing-rules bundle that APB Studio's rules viewer reads" (Makefile target `rules-bundle`); `json_representation.py` writes the `<artifact>.apb.json` sidecar published by `write_parsed_levels()`, documented in `docs/api.md` and `docs/result_io.md` as a compact scientific view of a result; apb-fasta's CHANGES notes that "apb-export's prolfqua target reads" its new `reported_leading_*` columns. These record conversion results, rules and provenance of the conversion inputs — none of them records settings chosen inside an interface, and no document in any repository describes a rerun path from interface settings.

Because the tool claims this part (four documented web apps) but its documented design — the repository documentation and the code of its entry points — contains no mechanism for recording interface-chosen settings with the results and no documented way to rerun without the interface, the criterion is ✗. The half that is met — results carry rich provenance (rules, plan JSON, sidecar) — is provenance of the conversion, not of interface settings, and does not cover the rerun clause.

- [apb2 "Choose an interface" table: only CLI and Python](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/index.md#L33-L38)
- [apb2 "Try it online": four external web apps](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L23-L28)
- [apb2 rules bundle builder docstring: writes the bundle the external viewer reads](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/scripts/build_rules_bundle.py#L1-L15)
- [apb2 Makefile: rules-bundle target](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/Makefile#L56-L57)
- [apb2 sidecar writer: compact JSON representation of a result](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/json_representation.py#L1-L6)
- [apb2 docs/api.md: sidecar published by write_parsed_levels](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/api.md#L138)
- [apb2 docs/result_io.md: sidecar lifecycle](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/result_io.md#L40-L46)
- [apb-catalog contributing: viewer implementations live in apbCatalogR / apb-catalog-ts](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/docs/contributing.md#L43)
- [apb-fasta CHANGES: apb-export's prolfqua target reads new columns](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/CHANGES.md#L25)

# Defects noticed

- none

# Not run

- The four hosted web apps (Rules viewer at fgcz-ms.uzh.ch/public/apb-rules, Catalog viewer at fgcz-ms.uzh.ch/public/apb-catalog, APB Studio at fgcz-ms.uzh.ch/public/apb-studio, APB Export at apps-dev.bfabric.org/apb-export) and the downstream implementations named in apb-catalog's docs (apbCatalogR, apb-catalog-ts) were not inspected: their source is not part of the pinned components, and the skill restricts network access to the given repositories. Only the documentation links to them inside the repositories were read.
- Nothing was installed or executed (no tests, builds, scripts or examples were run), per the review skill; all findings are source-traced.