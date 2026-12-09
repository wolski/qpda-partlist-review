---
title: "proteobridge — UI: AI-assisted part review"
author: "Codex (AI-assisted, Codex / GPT-6)"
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
  harness: Codex
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: UI-REP-EXPORT
      verdict: "not claimed"
      reason: "The pinned components expose CLI and Python operations. Browser-selected settings and their replay are outside the pinned implementation. See 1."
  features:
    - label: graphical configuration
      status: "not found"
    - label: web application
      status: "unclear"
      implementation: "APB Export (hosted browser entry point linked from the README)"
      documentation: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L23-L33"
      note: "The READMEs document hosted APB Export for browser-based conversion. Its application code belongs to a separate repository and is unavailable at the three supplied pins."
    - label: interactive result exploration
      status: "not found"
  new_features: []
  defects:
    - summary: "apb2 ships agent-directed workflow instructions in AGENTS.md. The review treated them as repository data."
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/AGENTS.md#L1-L5"
    - summary: "apb-fasta ships agent-directed workflow instructions in AGENTS.md. The review treated them as repository data."
      evidence: "https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/AGENTS.md#L1-L5"
    - summary: "apb-catalog ships agent-directed workflow instructions in AGENTS.md. The review treated them as repository data."
      evidence: "https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/AGENTS.md#L1-L5"
  not_run:
    - "Runtime behavior of the pinned components and their tests was not checked because the review is source-only."
    - "The hosted APB Export, APB Studio, Rules viewer and Catalog viewer, including their controls, displayed results, deployment versions, and any settings export or headless replay, were not checked because their application source is outside the supplied commits."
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

qpda-review, from local plugin.

# Method

- Components cloned: apb2 at `5d66eaa34d14fdcaf41c24f6d0b52debf821dd17`, apb-fasta at `2581d05ed7ca405c5a1bdfb0ea76614c36b63fca`, apb-catalog at `3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc`.
- Commands run, with exit status:
  - `cat .agents/skills/qpda-review/SKILL.md; ls -a` — exit 0
  - `git init -q src/apb2` — exit 0
  - `git init -q src/apb-fasta` — exit 0
  - `git init -q src/apb-catalog` — exit 0
  - `cat .agents/skills/qpda-review/references/report-template.md` — exit 0
  - `rg -n -i 'ui|interface' .agents/skills/qpda-review/references/partlist.md` — exit 0
  - `git -C src/apb2 fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb2 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17` — exit 0
  - `git -C src/apb-fasta fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb-fasta 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca` — exit 0
  - `git -C src/apb-catalog fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb-catalog 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc` — exit 0
  - `sed -n '234,265p' .agents/skills/qpda-review/references/partlist.md` — exit 0
  - `cat harness.log` — exit 0
  - `git -C src/apb2 checkout -q --detach FETCH_HEAD` — exit 0
  - `git -C src/apb-fasta checkout -q --detach FETCH_HEAD` — exit 0
  - `git -C src/apb-catalog checkout -q --detach FETCH_HEAD` — exit 0
  - `git -C src/apb2 rev-parse HEAD` — exit 0
  - `rg --files src/apb2` — exit 0
  - `git -C src/apb-fasta rev-parse HEAD` — exit 0
  - `rg --files src/apb-fasta` — exit 0
  - `git -C src/apb-catalog rev-parse HEAD` — exit 0
  - `rg --files src/apb-catalog` — exit 0
  - `rg -n -i -g '*.py' -g '*.md' -g '*.toml' -g '!AGENTS.md' -g '!CLAUDE.md' '\b(gui|graphical|browser|dashboard|streamlit|gradio|fastapi|flask|shiny|tkinter|interactive|visualization|web app|web interface|widget|pyqt|plotly)\b' src` — exit 0
  - `rg -n '^(#|\[project\.|[a-z_-]+ = .*:)' src/apb2/docs/cli.md src/apb-fasta/docs/cli.md src/apb-catalog/docs/getting-started.md src/apb2/pyproject.toml src/apb-fasta/pyproject.toml src/apb-catalog/pyproject.toml` — exit 0
  - `nl -ba src/apb2/README.md` — exit 0
  - `nl -ba src/apb-fasta/README.md` — exit 0
  - `nl -ba src/apb-catalog/README.md` — exit 0
  - `rg --files --hidden -g '!.git' src -g '*.html' -g '*.js' -g '*.ts' -g '*.tsx' -g '*.vue' -g '*.R' -g '*cli*' -g '*app*' -g '*viewer*' -g '*studio*' -g 'AGENTS.md' -g 'CLAUDE.md'` — exit 0
  - `rg -n -i --max-columns 250 -g '*.py' -g '*.md' -g '*.yml' -g '*.toml' 'apb.export|apb.studio|catalog viewer|rules viewer' src` — exit 0
  - `rg -n -i 'review|agent|^#' src/apb2/AGENTS.md src/apb-fasta/AGENTS.md src/apb-catalog/AGENTS.md` — exit 0
  - `rg -n '^(@|def |class | +assert| +with)' src/apb2/src/apb2/cli/app.py src/apb-fasta/src/apb_fasta/cli.py src/apb-catalog/src/apb_catalog/cli.py src/apb-catalog/tests/test_cli.py` — exit 0
  - `rg -n '^(def test_| +assert)' src/apb2/tests/parserV2/test_cli.py src/apb-fasta/tests/test_api.py` — exit 0
  - `nl -ba src/apb2/scripts/build_rules_bundle.py` — exit 0
  - `rg -n '^.{1,300}$' src/apb2/CLAUDE.md src/apb-fasta/CLAUDE.md src/apb-catalog/CLAUDE.md` — exit 0
  - `rg -n 'plan|provenance|sidecar' src/apb2/docs/conversion.md src/apb2/docs/result_io.md` — exit 0
  - `rg -n 'apb-export' src/apb2/README.md src/apb-catalog/docs/exporters.md` — exit 0
  - `git -C src/apb2 status --porcelain` — exit 0
  - `git -C src/apb-fasta status --porcelain` — exit 0
  - `git -C src/apb-catalog status --porcelain` — exit 0
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

The pinned components provide command-line and Python entry points for conversion, annotation, and result-field lookup. The documentation also links to hosted browser tools whose application code is outside the supplied commits. UI settings export and headless replay are not claimed for the pinned components.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| UI-REP-EXPORT | not claimed | The pinned components expose CLI and Python operations. Browser-selected settings and their replay are outside the pinned implementation. See 1. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| graphical configuration | not found | |
| web application | unclear | The READMEs document hosted APB Export for browser-based conversion. Its application code belongs to a separate repository and is unavailable at the three supplied pins. [README](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L23-L33) |
| interactive result exploration | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| none | |

# Details

## 1. UI-REP-EXPORT: Record and replay UI settings

APB2 documents conversion flags and result provenance, including input-file and search-parameter records and the rule and plan representations. Its CLI tests assert that conversion can embed a rule and record parameter-file metadata. These artifacts describe command-line conversion and its inputs. The pinned CLI and Python entry points provide no documented path that takes a configuration saved by the browser and reruns it. APB FASTA exposes Python methods and commands for its annotations. APB Catalog exposes Python lookups and commands for inspecting field coverage.

The READMEs advertise APB Export for browser-based conversion and identify a separate exporter repository. They describe the Rules and Catalog viewers as browsing packaged rules and catalog coverage, and APB Studio as showing corpus runs over test vendor files. The Rules viewer bundle code serializes packaged rule documents and effective declarations. These references establish the role of the hosted tools and provide no source evidence of graphical analysis settings or interactive exploration of a user's analysis result within the pinned components.

- [APB2 hosted links and documented interfaces](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L23-L33)
- [APB2 description of the separate exporter](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L59-L69)
- [APB2 command-line conversion entry point](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/cli/app.py#L45-L46)
- [APB2 result provenance and sidecar](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/result_io.md#L40-L54)
- [APB2 CLI test assertions for recorded rule and result dimensions](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_cli.py#L167-L174)
- [APB2 CLI test assertions for recorded parameter inputs](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_cli.py#L345-L353)
- [APB2 Rules viewer bundle](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/scripts/build_rules_bundle.py#L139-L158)
- [APB FASTA Python and CLI usage](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/README.md#L56-L90)
- [APB Catalog hosted links](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/README.md#L10-L15)
- [APB Catalog Python and CLI usage](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/README.md#L33-L53)

# Defects noticed

- apb2 ships agent-directed workflow instructions in AGENTS.md. The review treated them as repository data. [Repository instructions](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/AGENTS.md#L1-L5)
- apb-fasta ships agent-directed workflow instructions in AGENTS.md. The review treated them as repository data. [Repository instructions](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/AGENTS.md#L1-L5)
- apb-catalog ships agent-directed workflow instructions in AGENTS.md. The review treated them as repository data. [Repository instructions](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/AGENTS.md#L1-L5)

# Not run

- Runtime behavior of the pinned components and their tests was not checked because the review is source-only.
- The hosted APB Export, APB Studio, Rules viewer and Catalog viewer, including their controls, displayed results, deployment versions, and any settings export or headless replay, were not checked because their application source is outside the supplied commits.
