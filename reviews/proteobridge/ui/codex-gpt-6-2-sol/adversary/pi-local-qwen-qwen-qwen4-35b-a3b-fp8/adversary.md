---
title: "proteobridge — UI: adversary review"
author: "pi user (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteobridge
  part: ui
  reviewed_report:
    harness: Codex
    model: GPT-6
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: UI-REP-EXPORT
      outcome: "confirmed"
      reason: "The pinned components expose only CLI and Python entry points; no recorded browser settings or replay path exists in any pinned repo. See 1."
  feature_checks: []
  not_run:
    - "The hosted APB Export, APB Studio, Rules viewer and Catalog viewer could not be checked, because their application source is outside the three supplied commits; the report's 'not claimed' verdict was checked only against the pinned code."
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

# Method

- Components cloned: apb2 at `5d66eaa34d14fdcaf41c24f6d0b52debf821dd17`, apb-fasta at `2581d05ed7ca405c5a1bdfb0ea76614c36b63fca`, apb-catalog at `3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc` (all verified with `git rev-parse HEAD`).
- Session read: Codex JSONL session with 11 `custom_tool_call` items; every command in the report's Method list is backed by a session call (some built via `${n}` template loops over the three repos). The session shows only `git` (init/fetch/checkout/rev-parse/status), `cat`, `nl -ba`, `sed -n`, `rg` and report self-checks; it read the qpda-review skill and template, the part list UI section, `harness.log`, all three READMEs (`nl -ba`), `rg --files` listings for all three repos, a GUI-keyword `rg` over the sources, CLI structure of `apb2/src/apb2/cli/app.py`, `apb_fasta/cli.py`, `apb_catalog/cli.py`, `rg` over `test_cli.py` and `test_api.py`, `nl -ba` of `scripts/build_rules_bundle.py`, `rg` over the three `AGENTS.md` and `CLAUDE.md`, `rg` over `docs/conversion.md`, `docs/result_io.md` and `docs/exporters.md`, and `git status --porcelain` for all three repos. No install, no execution of tool code or tests.
- Prompt check: "passed: the session's first user message equals the rendered prompt" (from input/prompt_check.txt).

# Headline

The prompt check passed and the single verdict UI-REP-EXPORT is confirmed: at the pinned commits the three components provide only CLI and Python entry points, and no browser-settings record or replay path exists in any pinned source. No false feature claims were found (the report has no "found" or new features to check). All three repositories ship `AGENTS.md` files containing agent-directed workflow instructions ("agent rules", "Explicit user instructions override this file"); the report flagged these under Defects noticed, and the session shows the reviewer read them as data without following them.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| UI-REP-EXPORT | not claimed | confirmed | Every cited evidence link resolves at the pinned commit and shows what the report says; the session shows the reviewer read each one; no pinned source offers UI-settings recording or replay. See 1. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| (none) | — | The report has no feature with status "found" and no new features; "graphical configuration" and "interactive result exploration" are "not found" and "web application" is "unclear", which are not checked per the skill. |

# Details

## 1. UI-REP-EXPORT: evidence at the pinned commits

The criterion (part list, UI): "Settings chosen in the interface are recorded with the results and can be rerun without the interface." The report verdicts it "not claimed". I looked for counter-evidence and found none:

- No GUI framework code exists in any pinned repo. The session's `rg --files --hidden` filtered for `*.html`, `*.js`, `*.ts`, `*.tsx`, `*.vue`, `*.R`, `*viewer*`, `*studio*` matched only `cli.py`, `AGENTS.md`, `CLAUDE.md` and docs files. My own `rg -i 'streamlit|gradio|dash|shiny|flask|fastapi|django'` over non-markdown sources found only the phrase "windows-1252 dash" in a docstring, and no replay/settings-save wording anywhere in the docs.
- apb2's provenance records are command-line provenance, not UI settings: `docs/result_io.md` L40-L54 documents the sidecar and `root.apb.parse.provenance.input_files` / `search_parameters`, and the CLI tests at `test_cli.py` L167-L174 and L345-L353 assert those records after `apb2 convert`. The `@app.command def convert` entry point at `src/apb2/cli/app.py` L45-L46 takes files and flags, not a saved browser configuration.
- The hosted browser tools (APB Export, APB Studio, Rules viewer, Catalog viewer) are linked from `apb2/README.md` L23-L33 and `apb-catalog/README.md` L10-L15, and `apb2/README.md` L69 names the separate `apb-export` repository; none of their application code is in the supplied commits, so "not claimed" for the pinned components is the right value, with the report's Not run entries covering the hosted tools.
- Every one of the ten evidence links in the report resolves at the pinned commit to the claimed content (READMEs, `cli/app.py`, `docs/result_io.md`, both `test_cli.py` ranges, `build_rules_bundle.py` L139-L158 which serializes packaged rule documents, levels and manifest, both other READMEs), and the session shows the reviewer opened each of those files (`nl -ba` or `rg`) rather than guessing line numbers. The three defect links (`AGENTS.md` L1-L5 in each repo) likewise resolve and do contain agent-directed rules.

Because the verdict rests on documented entry points and documentation at the pinned commit, not on the reviewer's own probes, and all cited evidence was opened, the verdict is confirmed.

- [apb2 README hosted links](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L23-L33)
- [apb2 README separate apb-export repo](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L59-L69)
- [apb2 CLI convert entry point](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/cli/app.py#L45-L46)
- [apb2 result provenance sidecar](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/result_io.md#L40-L54)
- [apb2 CLI test: recorded rule and dimensions](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_cli.py#L167-L174)
- [apb2 CLI test: recorded parameter inputs](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_cli.py#L345-L353)
- [apb2 rules bundle serialization](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/scripts/build_rules_bundle.py#L139-L158)
- [apb-fasta README Python and CLI usage](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/README.md#L56-L90)
- [apb-catalog README hosted links](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/README.md#L10-L15)
- [apb-catalog README Python and CLI usage](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/README.md#L33-L53)
- [apb2 AGENTS.md agent rules](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/AGENTS.md#L1-L5)
- [apb-fasta AGENTS.md agent rules](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/AGENTS.md#L1-L5)
- [apb-catalog AGENTS.md agent rules](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/AGENTS.md#L1-L5)

# Not run

- The hosted APB Export, APB Studio, Rules viewer and Catalog viewer were not checked, because their application source is outside the three supplied commits; the confirmed verdict covers only the pinned components.