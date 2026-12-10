---
title: "alphapepttools — UI: adversary review"
author: "wolski (AI-assisted, Codex / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: alphapepttools
  part: ui
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: "Codex (version unavailable)"
  model: gpt-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: UI-REP-EXPORT
      outcome: "disputed"
      reason: "The plotting citation lists imports and the named plot functions return None, although the pinned design supports the underlying not-claimed conclusion. See 1."
  feature_checks: []
  not_run:
    - "Runtime plotting, notebook interactions, and tests were not exercised under the source-only review rules."
    - "The exact Codex harness version and public model variant were unavailable in the session metadata."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: alphapepttools
> Part: ui
> Components, each to be cloned at the given version:
> - alphapepttools: https://github.com/MannLabs/alphapepttools at v0.5.1
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: alphapepttools at `a72c02b051954b2bc63b8b3abf89d58c2fad7445` (tag `v0.5.1`).
- Session read: The reviewer opened the review skill, part list and report template, and listed the standards directory. They cloned the tag, checked HEAD, listed the checkout and package tree, and opened `README.md`, `docs/index.md`, `docs/api.md`, `docs/tutorials.md`, `CHANGELOG.md`, `docs/changelog.md`, `pyproject.toml`, both cited package initializers and lines 1–120 of `pl/figure.py`. They ran grep searches for UI, notebook, plotting and CLI terms, including searches targeting `docs/references.md` and `docs/conf.py`. Test files appeared in the listing and grep output, but the session shows no dedicated test-file read to support the report's statement that tests were read. The report abbreviates its grep commands, and the two broad UI searches used different patterns and filters. The session also shows an environment check, a harness version and date check, a write and read-back of `report.md`, and three YAML validation attempts. The final Ruby validation succeeded after Python lacked PyYAML and the first Ruby attempt rejected the date type.
- Prompt check: “passed: the session's first user message equals the rendered prompt”

# Headline

Zero verdicts were confirmed and one was disputed because the plotting citation does not substantiate the return-value claim. There were zero false feature claims and no found or new features to check. The session shows no installation or execution of alphapepttools.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| UI-REP-EXPORT | not claimed | disputed | The cited plotting range lists imports, and the named plot functions return `None`. The documented design still supports the underlying conclusion. See 1. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |

# Details

## 1. UI-REP-EXPORT: Plotting citation does not support the return-value claim

The criterion asks whether settings chosen in an interface are recorded with results and can be rerun without that interface. It references no standards. The session shows that the reviewer opened every cited range. The API reference and package initializer agree on the six public modules, and the README documents programmatic Matplotlib visualization. The dependency block lists Matplotlib, and the Hatch browser command opens built Sphinx documentation. Searches of the package, tests and notebooks found no documented analysis UI or tool-provided widget for exploring results. The notebook `ipywidgets` hits were stored tqdm progress warnings. Figure export delegates to `fig.savefig`.

The plotting initializer at lines 1–23 lists imports and leaves the functions' return values unspecified. The implementations annotate `scatter`, `barplot`, `boxplot`, `violinplot` and `volcano` with `-> None`. The figure factory returns a figure and an `AxisManager`. The design evidence supports “not claimed,” but the incorrect description of the cited plotting code makes the submitted verdict disputed under the citation rule.

- [Package initializer](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/__init__.py#L1-L5)
- [API reference](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/api.md#L1-L143)
- [Plotting initializer](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pl/__init__.py#L1-L23)
- [README design choices](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/README.md#L23-L35)
- [Runtime dependencies](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/pyproject.toml#L26-L41)
- [Documentation browser command](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/pyproject.toml#L104-L108)
- [Tutorial index](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/tutorials.md#L5-L35)
- [Scatter signature](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pl/plots.py#L1399-L1418)
- [Figure creation and export](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pl/figure.py#L660-L752)

# Not run

- Runtime plotting, notebook interactions, and tests were not exercised under the source-only review rules.
- The exact Codex harness version and public model variant were unavailable in the session metadata.
