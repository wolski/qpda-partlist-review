---
title: "proteobridge — UI: adversary review"
author: "qpda-adversary-review (AI-assisted, Codex / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteobridge
  part: ui
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: Codex
  model: GPT-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: UI-REP-EXPORT
      outcome: "confirmed"
      reason: "The pinned components document no workflow that records settings chosen in a UI with the results and reruns them outside that UI. See 1."
  feature_checks: []
  not_run:
    - "The linked browser deployments and their implementations were outside the three pinned checkouts, so their settings and rerun behavior were not verified."
    - "The components, dependencies, tests, examples, and build scripts were inspected only as source where relevant. Runtime verification was outside the review method."
    - "The exact Codex harness version and model variant were unavailable in the run metadata."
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

- Components cloned: apb2 at `5d66eaa34d14fdcaf41c24f6d0b52debf821dd17`, apb-fasta at `2581d05ed7ca405c5a1bdfb0ea76614c36b63fca`, apb-catalog at `3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc`.
- Session read: The reviewer opened the review skill, part list, report template, all three READMEs, the cited sections of the APB2 and FASTA documentation indexes, excerpts from the catalog index, all three CLI definitions, and the cited APB2 dependency block. The session records the three pinned checkouts and SHA checks, directory listings, file-type searches with `find`, keyword searches with `grep` over source, documentation, dependencies and tests, and numbered excerpts with `nl` and `sed`. The reviewer inspected environment and harness metadata, wrote and edited the report, attempted Python YAML validation, validated with Ruby, read back the report, and checked repository status. Test inspection shown in the session consisted of search output.
- Prompt check: `passed: the session's first user message equals the rendered prompt`

# Headline

One verdict was confirmed and zero were disputed, with zero false feature claims across zero eligible feature rows. The session shows no installation or execution of the reviewed tool. All three repositories contain agent-directed text in `AGENTS.md` prescribing a reply style and directing agents to a local configuration, which I treated as repository evidence.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| UI-REP-EXPORT | not claimed | confirmed | The pinned components document no workflow that records settings chosen in a UI with the results and reruns them outside that UI. See 1. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |

# Details

## 1. UI-REP-EXPORT: Settings recorded with results and rerunnable outside the interface

The criterion has no referenced standards. The original session returned every cited verdict range in its numbered excerpts. I reopened each range at the pinned SHA. The three CLI slices declare Cyclopts applications, the APB2 interface table and FASTA index link to CLI and Python documentation, and the APB2 dependency slice contains the declared base dependencies.

The pinned APB2 README and index advertise four externally hosted browser tools, including conversion through APB Export. Those descriptions do not claim that browser choices are saved with results for a headless rerun. I checked the strongest nearby alternatives in source. APB2's rules-bundle script supplies precomputed rule documents and their selection evidence to a viewer that displays them. The catalog's Markdown coverage report embeds a command rendered from CLI arguments. Both paths start with settings or inputs supplied outside a graphical or web interface. Searches across the pinned source, docs and tests for app entry points, interactive prompts, UI frameworks and saved rerun configurations found no documented workflow satisfying the criterion.

- [APB2 CLI declaration](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/cli/app.py#L17)
- [APB2 interface table](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/index.md#L33-L38)
- [Catalog CLI declaration](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/src/apb_catalog/cli.py#L20-L24)
- [FASTA CLI declaration](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/src/apb_fasta/cli.py#L15-L19)
- [FASTA interface links](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/docs/index.md#L34-L36)
- [APB2 base dependencies](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/pyproject.toml#L26-L41)
- [Hosted tools in the APB2 README](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L23-L28)
- [APB2 rules viewer bundle](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/scripts/build_rules_bundle.py#L1-L14)
- [Catalog Markdown command provenance](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/src/apb_catalog/cli.py#L159-L188)
- [APB2 agent-directed text](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/AGENTS.md#L142), [FASTA agent-directed text](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/AGENTS.md#L39), [catalog agent-directed text](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/AGENTS.md#L85)

# Not run

- The linked browser deployments and their implementations were outside the three pinned checkouts, so their settings and rerun behavior were not verified.
- The components, dependencies, tests, examples, and build scripts were inspected only as source where relevant. Runtime verification was outside the review method.
- The exact Codex harness version and model variant were unavailable in the run metadata.
