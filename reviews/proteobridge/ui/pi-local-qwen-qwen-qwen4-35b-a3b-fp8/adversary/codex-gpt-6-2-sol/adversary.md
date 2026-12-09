---
title: "proteobridge — UI: adversary review"
author: "Wolski (AI-assisted, Codex version unrecorded / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteobridge
  part: ui
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: Codex version unrecorded
  model: GPT-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: UI-REP-EXPORT
      outcome: "disputed"
      reason: "The pinned docs do not establish UI-settings replay, but the cited catalog line does not identify the hosted viewer implementation. See 1."
  feature_checks: []
  not_run:
    - "The four hosted apps and downstream repositories were outside the supplied pins. Their live settings, export contents, and replay behavior were not checked."
    - "Runtime behavior was not checked. The adversary skill requires source inspection without installing or executing the tool."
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

- Components cloned: apb2 at 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17, apb-fasta at 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca, apb-catalog at 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc. All three checked-out HEADs matched.
- Session read: audited the pi tool calls and their results. The reviewer read the review skill, part list, and report template, fetched and checked out the three pins, and checked their HEADs.
  - Opened all three repository READMEs, both app-bearing documentation indexes, the two bundle builders, the two Makefiles, the apb2 and apb-fasta changelogs, the apb2 CLI and API snippets, the sidecar implementation, and the cited passages in the API, result I/O, and catalog contributing docs. Searches covered dependency manifests, browser and GUI terms, CLI prompts, and sidecar references. Some source and test searches returned filenames only.
  - Ran `grep`, `rg`, `head`, `sed`, `nl`, `ls`, and supporting shell commands for inspection. Ran harness version and environment checks and Python and Ruby front-matter checks. The final Ruby check parsed the original YAML. The post-write source read at session line 78 returned the Makefile, API, result I/O, contributing, changelog, and interface-table citations. The log shows no tool installation or execution.
  - The report's command list omits pipeline stages and ancillary checks. Its no-match proteobridge search was logged with `| head` and no exit-1 diagnostic. The GUI word search listing two fixtures is in the session. The session also contains a separate no-output, exit-1 result for the manifest dependency search.
- Prompt check: `passed: the session's first user message equals the rendered prompt`

# Headline

Zero verdicts confirmed, one disputed, and zero false feature claims among eligible feature entries. The session shows no tool installation or execution. All three repositories contain agent-directed instructions in `AGENTS.md`, including command recipes and an apb-fasta directive to read local assistant settings, which were treated as repository data.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| UI-REP-EXPORT | ✗ | disputed | The pinned docs do not establish UI-settings replay, but the cited catalog line does not identify the hosted viewer implementation. See 1. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |

# Details

## 1. UI-REP-EXPORT: Hosted viewer citation overstates the evidence

The criterion requires recording interface-selected settings with results and rerunning with those settings without the interface. The UI part lists no external standards for this criterion. The reviewer opened every verdict citation, including passages checked after writing the report. The contributing-page citation at line 43 identifies apbCatalogR and apb-catalog-ts as bundle readers. It does not identify either as the hosted Catalog viewer implementation or establish where the four hosted interfaces are implemented. That mismatch warrants disputing the verdict under the citation rule. The cited sidecar passages establish scientific result publication and likewise supply no evidence that a hosted viewer consumes the sidecar. The report also overstates the distribution of the app list: the apb-fasta README does not carry it.

The available design evidence still points toward the report's negative conclusion. The rules builder and Makefile identify a real viewer input, and the FASTA changelog identifies columns read by a prolfqua export target. APB2 documents `rule_json`, `plan_json`, and a separate `export` provenance record. The metadata specification gives the record's placement and shape but does not identify its contents as browser selections. The CLI takes vendor data and explicit options, the API's reformat operation starts from an existing result, the catalog documents scripted equivalents for some export targets, and Studio has a corpus command. None of those documented paths takes settings saved by a hosted app and replays its run.

The report marks all three feature rows `unclear` and proposes no new feature. There are no eligible feature checks.

- [Hosted app descriptions](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L23-L28)
- [Documented command line and Python interfaces](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/index.md#L33-L38)
- [Rules bundle publisher and its viewer contract](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/scripts/build_rules_bundle.py#L1-L15)
- [Rules bundle target](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/Makefile#L56-L57)
- [Scientific sidecar contents](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/json_representation.py#L1-L6)
- [Sidecar publication and reformatting](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/api.md#L138)
- [Sidecar lifecycle](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/result_io.md#L40-L46)
- [Bundle readers named in the disputed citation](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/docs/contributing.md#L43)
- [FASTA columns read by an export target](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/CHANGES.md#L25)
- [FASTA overview without the hosted app list](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/README.md#L6-L16)
- [Export and parser provenance](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/metadata_specification.md#L48-L73)
- [Inputs to headless conversion](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/cli.md#L15-L33)
- [Scripted equivalents for selected export targets](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/docs/exporters.md#L1-L3)
- [APB Studio corpus command](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/adding_a_format.md#L254-L263)
- [apb2 agent instructions](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/AGENTS.md#L1-L19)
- [apb-fasta agent output instructions](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/AGENTS.md#L35-L39)
- [apb-catalog agent instructions](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/AGENTS.md#L1-L17)

# Not run

- The four hosted apps and downstream repositories were outside the supplied pins. Their live settings, export contents, and replay behavior were not checked.
- Runtime behavior was not checked. The adversary skill requires source inspection without installing or executing the tool.
