---
title: "msmu — UI: adversary review"
author: "Wolski (AI-assisted, Codex CLI 0.174.0 / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: msmu
  part: ui
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: Codex CLI 0.174.0
  model: GPT-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: UI-REP-EXPORT
      outcome: "disputed"
      reason: "The cited provenance range covers parameter recording but omits the documented replay behavior. See 1."
  feature_checks:
    - label: interactive result exploration
      outcome: "false claim"
      reason: "The cited range contains the volcano signature and example only and omits the claimed plotting implementations. See 2."
  not_run:
    - "Runtime behavior, tests and examples were not executed under the skill's source-only rules."
    - "The published documentation site and external integrations were outside the pinned repository check."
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

- Components cloned: `msmu` at `fafd424cfe6f96e45f34524878d6983b5c4d4d82` (`v0.4.5`).
- Session read: The pi log shows the clone and Git pin checks, directory listings, source searches, and numbered excerpts. The reviewer opened the review skill, part list, report template and general standards, then `README.md`, `pyproject.toml`, `docs/index.md`, `docs/nav.md`, the provenance and visualization guides, `msmu/__init__.py`, the plotting package initializer, facade, template, utilities, embedding, statistics and summary modules, `msmu/_read_write/_export.py`, and `tests/test_plotting_plots.py`. The log also shows harness metadata checks, a report write and readback, a failed Python YAML parse attempt, and a successful Ruby YAML parse of the report.
- Prompt check: passed, quoted from `input/prompt_check.txt`: “passed: the session's first user message equals the rendered prompt”.

# Headline

Zero verdicts were confirmed, one was disputed, and one feature claim failed the cited-evidence check. The reviewer opened every cited file, and the session shows no installation or execution of msmu or its tests.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| UI-REP-EXPORT | not claimed | disputed | The cited provenance range covers parameter recording but omits the documented replay behavior. See 1. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| interactive result exploration | false claim | The cited range contains the volcano signature and example only and omits the claimed plotting implementations. See 2. |

# Details

## 1. UI-REP-EXPORT: Replay falls outside the cited range

The criterion covers settings selected in a graphical or web interface and has no assigned standards. The reviewer opened all three cited files. The README and dependency list describe a Python library with Plotly. The public entry points and visualization guide expose plotting through Python calls, and the plotting tests assert that figure generation preserves the analysis state and history. Searches of package source, documentation and tutorials found no graphical analysis configuration or web application. These findings support the substance of “not claimed.” The report also attributes programmatic replay to the provenance citation at lines 12–18, which lists recorded fields and omits replay. The same guide documents replay at lines 70–78, which the reviewer also read. Under the skill’s cited-range rule, the mismatch makes the verdict disputed.

- [README package and feature overview](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/README.md#L3-L30)
- [Declared dependencies](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/pyproject.toml#L17-L34)
- [Public package entry points](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/__init__.py#L7-L24)
- [Plotting history assertions](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_plotting_plots.py#L19-L39)
- [Cited recorded fields](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/provenance.md#L12-L18)
- [Replay documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/provenance.md#L70-L78)

## 2. interactive result exploration: The evidence link covers only the volcano example

The reviewer opened the plotting source and the visualization guide. The guide’s cited line describes QC and exploratory figures using Plotly. The code citation at lines 11–44 gives the volcano function signature, return contract and a `fig.show()` example. The hover configuration and figure return are below that range, and the other eight functions are in separate modules linked by the plotting facade. The pinned code supports interactive inspection through Plotly, including a volcano hover tooltip with the feature, fold change and p-value. The feature row receives “false claim” under the cited-range rule because its single implementation citation misses the actual figure construction and the rest of the listed API.

- [Cited volcano signature and example](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_plotting/_plots_statistics.py#L11-L44)
- [Cited visualization documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/visualization.md#L3)
- [Volcano hover configuration](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_plotting/_plots_statistics.py#L58-L68)
- [Volcano figure return](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_plotting/_plots_statistics.py#L126-L128)
- [Facade linking the plotting implementations](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_plotting/_plots.py#L3-L11)

# Not run

- Runtime behavior, tests and examples were not executed under the skill's source-only rules.
- The published documentation site and external integrations were outside the pinned repository check.
