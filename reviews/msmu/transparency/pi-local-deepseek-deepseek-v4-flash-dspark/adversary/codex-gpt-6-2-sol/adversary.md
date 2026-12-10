---
title: "msmu — Transparency: adversary review"
author: "Codex (AI-assisted, Codex version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: msmu
  part: transparency
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: "Codex version unavailable"
  model: "GPT-6"
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: TRN-PRV-VALUE
      outcome: "confirmed"
      reason: "The filter and missing-data paths provide axis-level masks and no per-value history. See 1."
    - criterion: TRN-PRV-STEP
      outcome: "disputed"
      reason: "Differential-expression parameters stay on the input MuData, and the cited test range does not assert parent lineage. See 2."
    - criterion: TRN-STD-REPRO
      outcome: "disputed"
      reason: "The report did not inspect the numbered publication panels, and its citations do not establish which paper those panels target. See 3."
  feature_checks: []
  not_run:
    - "The bioRxiv full text and figure captions could not be retrieved, so the correspondence between preprint results and the checked-in workflows remains unverified."
    - "Runtime behavior, H5MU round-trips, tests, and reproduction workflows were not executed under the read-only review rules."
    - "The exact Codex harness version and deployed model identifier were not available in the supplied metadata."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: msmu
> Part: transparency
> Components, each to be cloned at the given version:
> - msmu: https://github.com/bertis-informatics/msmu at v0.4.5
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: `msmu` at `fafd424cfe6f96e45f34524878d6983b5c4d4d82` (tag `v0.4.5`).
- Session read: The pi transcript records the review skill, part list, template, and three standards files being opened. Repository reads and excerpts cover `README.md`; `docs/index.md` and `docs/nav.md`; the provenance, filter, visualization, and DE guides; the Fulcher index and requirements; and the start of its generated script. The reviewer opened `msmu/_provenance.py`, `_core/{_provenance,_replay,_status}.py`, `_preprocessing/{__init__,_filter,_missingness,_normalise}.py`, `_plotting/{__init__,_trace,_plots,_plots_distribution,_plots_summary}.py`, and `tests/test_provenance.py`. The two notebook source extracts were `verification.ipynb` and `dda-tmt.ipynb`. The session shows `git clone`, `git rev-parse`, `git log`, directory listings and searches with `ls`, `find`, `sort`, `grep`, `head`, `nl -ba`, `sed -n`, and `wc`, and metadata or formatting commands including `cd`, `echo`, `env`, `pi --version`, `date`, and `awk`. Python decoded notebook JSON and attempted to validate the report YAML. The YAML attempt failed because PyYAML was absent. The session shows no `rg` call despite the report listing it. The write and edit calls targeted `report.md` only.
- Prompt check: `passed: the session's first user message equals the rendered prompt`

# Headline

One verdict was confirmed and two were disputed. There were zero false feature claims across zero eligible feature entries. The review session shows no installation or execution of msmu, and the inspected repository evidence contained no instructions addressed to reviewers.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| TRN-PRV-VALUE | ✗ | confirmed | The filter and missing-data paths provide axis-level masks and no per-value history. See 1. |
| TRN-PRV-STEP | ✓ | disputed | Differential-expression parameters stay on the input MuData, and the cited test range does not assert parent lineage. See 2. |
| TRN-STD-REPRO | ✗ | disputed | The report did not inspect the numbered publication panels, and its citations do not establish which paper those panels target. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |

# Details

## 1. TRN-PRV-VALUE: Filtering records sample and feature masks

The reviewer opened all five cited evidence ranges. `add_filter` stores a feature or sample mask and records the rule for named filters. `apply_filter` subsets the observation and feature axes. The preprocessing exports have no imputation entry point, the DE guide explicitly says that `run_de()` does not impute, and the Fulcher workflow documents PIMMS as the external imputation step. Searches for missingness masks, observed-value state, and imputation turned up working calculations and a tutorial layer without a record of each individual value's history.

- [Mask storage and named filter rules](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_filter.py#L113-L145)
- [Filter application](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_filter.py#L294-L297)
- [Public preprocessing exports](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/__init__.py#L17-L36)
- [DE missing-value behavior](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L26-L30)
- [Tutorial imputation step](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/2024_Fulcher/index.md#L9-L18)

## 2. TRN-PRV-STEP: Differential-expression history stays on the input

The reviewer opened every cited file, including the full provenance implementation. The design records supported calls and their parameters, and the history stays with MuData outputs through H5MU serialization as documented. The public DE path returns a separate `DeaResult`. The decorator describes that result in the event and puts the log on the input MuData. An independently retained DE result or its exported table therefore lacks the processing history. This follows the documented return path. The cited test range checks two recorded arguments and an empty `source_event`; it does not assert parent lineage or function names. The event initializer also leaves `outputs` empty, with actual output references populated later in the wrapper.

- [Documented provenance scope and storage](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/provenance.md#L3-L18)
- [Documented DE return type](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L1-L5)
- [Event initialization](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L573-L585)
- [DE result handling and log destination](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L646-L666)
- [DE result fields and table conversion](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_de_base.py#L127-L155)
- [Cited test assertions](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_provenance.py#L38-L48)

## 3. TRN-STD-REPRO: The figure notebook warrants a publication comparison

G1.5 concerns availability of code for results that underpin performance claims in associated publications. The reviewer opened each cited file. The provenance guide and replay implementation establish workflow replay and script export, and the Fulcher index identifies the dataset's source and points to a publication-figure notebook. Those lines do not identify the publication for which the notebook generates figures. The session shows that the reviewer inspected the index and the start of the generated script. It does not show an opening of Appendix B itself or the msmu preprint. At the pinned tag, Appendix B names numbered panels for protein identifications, differential expression, and identification-set agreement, among others. The fact that Fulcher et al. supplied the data does not establish which publication used those reanalyses. The cited evidence is insufficient to conclude that the code needed for the msmu publication is missing. BioRxiv metadata identifies a second version under the same DOI. [bioRxiv version record](https://connect.biorxiv.org/qr/2026.01.07.698308)

- [Workflow replay and exports](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/provenance.md#L70-L89)
- [Replay and script-export entry points](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_replay.py#L262-L286)
- [Script-export contract](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_replay.py#L384-L396)
- [Dataset source and figure appendix](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/2024_Fulcher/index.md#L1-L16)
- [Appendix B purpose](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/2024_Fulcher/B_figures.ipynb#L4-L11)
- [Protein-identification panel](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/2024_Fulcher/B_figures.ipynb#L80)
- [Identification-set agreement panel](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/2024_Fulcher/B_figures.ipynb#L11821)
- [msmu preprint citation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/README.md#L51-L55)

# Not run

- The bioRxiv full text and figure captions could not be retrieved, so the correspondence between preprint results and the checked-in workflows remains unverified.
- Runtime behavior, H5MU round-trips, tests, and reproduction workflows were not executed under the read-only review rules.
- The exact Codex harness version and deployed model identifier were not available in the supplied metadata.
