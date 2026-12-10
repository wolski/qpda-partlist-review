---
title: "alphapepttools — Workflow: adversary review"
author: "QPDA review pipeline (AI-assisted, Codex / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: alphapepttools
  part: workflow
  reviewed_report:
    harness: pi
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: "Codex (version unavailable)"
  model: GPT-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: WRK-REP-RECORD
      outcome: "confirmed"
      reason: "The reviewed outputs do not establish complete recording of version, parameters and seeds with the results. See 1."
    - criterion: WRK-REP-RERUN
      outcome: "confirmed"
      reason: "The tests and documented rerun options do not demonstrate equality across workflow runs. See 2."
    - criterion: WRK-STD-EXTTEST
      outcome: "confirmed"
      reason: "CI is configured to run an example workflow, but the developer guide does not document the conditions for the notebook suite. See 3."
  feature_checks:
    - label: "interactive end-to-end analysis notebook"
      outcome: "confirmed"
      reason: "The tutorial index lists study notebooks, and the CSF notebook implements an analysis from data loading through results. See 4."
  not_run:
    - "Notebook execution, CI pass status and result equality were not checked because the audit is source-only."
    - "The version of the Codex harness was not available in the audit metadata."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: alphapepttools
> Part: workflow
> Components, each to be cloned at the given version:
> - alphapepttools: https://github.com/MannLabs/alphapepttools at v0.5.1
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: alphapepttools at `a72c02b051954b2bc63b8b3abf89d58c2fad7445` (tag `v0.5.1`).
- Session read:
  - The reviewer used `read`, `ls`, `grep`, `head` and `sed -n` on the review skill, part list, report template and general standards. The session records the clone, `git rev-parse HEAD` and a clean `git status --porcelain`.
  - Repository reads via `read`, `cat`, `nl -ba`, `grep` and `sed -n` covered `README.md`, `docs/tutorials.md`, `docs/contributing.md`, `pyproject.toml`, `tests/integration/test_alphaquant_pipeline.py`, `tests/docs/test_docs.py`, `tests/run_notebook_tests.sh`, `.github/workflows/test.yaml`, `.github/workflows/test_notebooks.yaml`, `docs/notebooks/data_handler.py`, and parts of `src/alphapepttools/data/datasets.py`. The reviewer also searched `__init__.py`, `_utils.py`, `_decorator.py`, and the source tree for version, parameter and metadata handling.
  - The reviewer searched the study notebooks for random seeds, opened the cited study 01 cells via `sed -n`, and used `find`, `ls` and `grep` to search repository paths and source for workflow entry points, configuration, containers and workflow managers. The report simplifies several pipelines in its command list. The pyproject search actually ran through `head` and returned a successful tool status with empty output, so the claimed exit code 1 was not separately recorded.
  - The session shows environment and date checks, a write to `report.md`, Python and Ruby YAML checks against that report, a Node availability check and a link-prefix search. The cited repository evidence files were opened. The session shows no installation or execution of alphapepttools.
- Prompt check: “passed: the session's first user message equals the rendered prompt”

# Headline

All three verdicts were confirmed and one proposed feature was verified, with zero false feature claims. The report missed partial provenance in study 05 and cached results in study 02, and the session shows no installation or execution of the reviewed tool.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| WRK-REP-RECORD | ✗ | confirmed | The reviewed outputs do not establish complete recording of version, parameters and seeds with the results. See 1. |
| WRK-REP-RERUN | ✗ | confirmed | The tests and documented rerun options do not demonstrate equality across workflow runs. See 2. |
| WRK-STD-EXTTEST | ✗ | confirmed | CI is configured to run an example workflow, but the developer guide does not document the conditions for the notebook suite. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| interactive end-to-end analysis notebook | confirmed | The tutorial index lists study notebooks, and the CSF notebook implements an analysis from data loading through results. See 4. |

# Details

## 1. WRK-REP-RECORD: incomplete run provenance

The README describes standalone functions and the tutorial index identifies the workflow entry points. The cited integration test checks an output schema with a method field and no version, parameter or seed fields. Study 05 supplies a counterexample to the report's blanket claim that nothing is recorded. Its checked-in notebook preserves model settings and a seed alongside analysis output, and its final cell calls `session_info()`. That final cell has no stored output in the pinned notebook. The study therefore shows partial provenance, while the full criterion calls for version, parameters and seeds with the results.

- [README design](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/README.md#L23-L27)
- [Workflow tutorial index](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/tutorials.md#L5-L18)
- [Expected result columns](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/integration/test_alphaquant_pipeline.py#L58-L76)
- [Study 05 model settings and seed](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_05_multimodal.ipynb#L1400-L1417)
- [Study 05 session information cell](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_05_multimodal.ipynb#L2879-L2896)

## 2. WRK-REP-RERUN: rerun equality is unverified

The integration test calls the analysis once and checks the returned schema, counts and some identifying values. The notebook runner executes the selected notebooks once, and the contributor guide asks authors to rerun notebooks when necessary. Study 02 does document how to rerun one AlphaQuant step by changing `REPROCESS`, which the report missed. That branch writes a cache and contains no comparison with the previous results. G5.5 concerns fixed seeds for correctness tests. A fixed seed or a rerun option by itself does not demonstrate full-workflow result equality.

- [Integration test call and assertions](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/integration/test_alphaquant_pipeline.py#L80-L100)
- [Notebook test runner](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/run_notebook_tests.sh#L1-L16)
- [Notebook maintenance guidance](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/contributing.md#L269-L278)
- [Study 02 rerun and cache branches](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_02_peptidomics_pelsa.ipynb#L601-L619)

## 3. WRK-STD-EXTTEST: notebook tests lack developer run guidance

The CI workflow invokes the runner on pushes to `main`, pull requests and a schedule. The runner excludes three listed studies and one supplementary notebook. Study 01 downloads example data and performs differential expression. Study 02 loads cached AlphaQuant results with its default settings, so notebook execution alone does not establish that both studies rerun every analysis step.

The report overstates the G5.10 gap. The notebook invocation uses the explicit `--nbmake` flag within pytest, while ordinary CI runs pytest without it. The notebook CI job supplies the flag on every invocation. G5.12 still supports the negative verdict. The CI matrix and the runtime note beside study 02's optional AlphaQuant step give some context, but the contributor guide provides no run conditions for the extended notebook suite. Its pointer to an upstream feature request is a separate documentation discrepancy and is unnecessary to this verdict.

- [Notebook CI triggers](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/.github/workflows/test_notebooks.yaml#L3-L9)
- [Notebook CI invocation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/.github/workflows/test_notebooks.yaml#L62-L75)
- [Ordinary CI test invocation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/.github/workflows/test.yaml#L87-L93)
- [Notebook selection and opt-in pytest flag](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/run_notebook_tests.sh#L5-L16)
- [Study 01 example input and loading](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_01_biomarker_csf.ipynb#L220-L234)
- [Study 01 differential expression](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_01_biomarker_csf.ipynb#L1988-L1999)
- [Study 02 cache and runtime note](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_02_peptidomics_pelsa.ipynb#L601-L619)
- [Contributing guide CI discussion](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/contributing.md#L185-L200)
- [Contributing guide notebook section](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/contributing.md#L269-L278)

## 4. interactive end-to-end analysis notebook: documented study entry point

The cited study 01 cell downloads and loads data and displays a preview. The same notebook runs differential expression and presents the results in a volcano plot. The tutorial index explicitly lists this notebook under end-to-end workflows. The proposed label is neutral and none of the five workflow rows covers an interactive study notebook. The configuration-file row requires a non-interactive run driven by a configuration file.

- [End-to-end workflow index](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/tutorials.md#L5-L18)
- [Notebook data loading and preview](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_01_biomarker_csf.ipynb#L220-L234)
- [Notebook differential expression](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_01_biomarker_csf.ipynb#L1988-L1999)
- [Notebook results plot](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_01_biomarker_csf.ipynb#L2051-L2079)

# Not run

- Notebook execution, CI pass status and result equality were not checked because the audit is source-only.
- The version of the Codex harness was not available in the audit metadata.
