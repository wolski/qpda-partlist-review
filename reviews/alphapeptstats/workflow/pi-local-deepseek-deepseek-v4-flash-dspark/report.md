---
title: "alphapeptstats — Workflow: AI-assisted part review"
author: "wolski (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-08
qpda:
  schema: 1
  kind: review
  tool: alphapeptstats
  part: workflow
  components:
    - name: alphapeptstats
      repository: https://github.com/MannLabs/alphapeptstats
      version: cfcaf9092a3b45b701d24519ac5be031032f5b06
      commit: cfcaf9092a3b45b701d24519ac5be031032f5b06
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: WRK-REP-RECORD
      verdict: "✗"
      reason: "Tool version and analysis/preprocessing parameters are recorded, but the random seeds that drive imputation, normalisation and permutation are not recorded with the results. See 1."
    - criterion: WRK-REP-RERUN
      verdict: "✗"
      reason: "Individual preprocessing correctness tests use fixed inputs and deterministic seeds, but there is no test or documented procedure that reruns the workflow and shows identical results. See 2."
    - criterion: WRK-STD-EXTTEST
      verdict: "✗"
      reason: "GUI-page tests and the getting-started notebook run parts of the workflow on example data, but there is no flag-gated extended-test suite (G5.10) and no developer documentation of extended-test conditions (G5.12). See 3."
  features:
    - label: full run without interaction, from a configuration file
      status: not found
    - label: container image (Docker, Apptainer)
      status: found
      implementation: Dockerfile built with ENTRYPOINT ["alphastats","gui"]; image published via publish_docker_image.yml
      evidence: https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/Dockerfile#L1-L27
      documentation: https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/README.md#L81-L94
    - label: pre-execution parameter validation
      status: unclear
      note: "Code exists — AnalysisComponent.do_analysis runs _nan_check/_pre_analysis_check before _do_analysis, DataSet._check_loader validates the loader, and Preprocess.preprocess rejects unknown keyword arguments — but no repository documentation describes a pre-execution parameter validation step, and the checks are scattered across individual analyses rather than validating one workflow configuration."
    - label: re-entry or restart from any step
      status: unclear
      note: "SessionManager saves and loads the whole session state (dataset, workflow and saved analyses) and the sidebar/Home page expose Save/Load session, but the GUI is a fixed page sequence and there is no arbitrary module order or per-step restart, nor documentation of such a capability."
    - label: workflow manager integration (Nextflow, Snakemake)
      status: not found
  new_features:
    - label: programmatic scripted workflow (library API / notebook)
      implementation: "alphastats.dataset.dataset.DataSet (constructor, preprocess, diff_expression_analysis, plotting) and nbs/getting_started.ipynb"
      evidence: https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L52-L110
      documentation: https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L6-L20
  defects:
    - summary: "CLAUDE.md contains guidance addressed to an AI coding agent (Claude Code), instructing how to run tests, develop and add features; per the review rules such instructions were not followed."
      evidence: https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/CLAUDE.md#L1-L30
  not_run:
    - "Nothing was installed, built or executed. All tests, notebooks and scripts were read, not run; all evidence is source-traced."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: alphapeptstats
> Part: workflow
> Components, each to be cloned at the given version:
> - alphapeptstats: https://github.com/MannLabs/alphapeptstats at cfcaf9092a3b45b701d24519ac5be031032f5b06
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from a local plugin at `<repository>/skills/qpda-review`.

# Method

- Components cloned: alphapeptstats at `cfcaf9092a3b45b701d24519ac5be031032f5b06`.
- Commands run, verbatim, with their exit status:
  - `git init -q src/alphapeptstats && git -C src/alphapeptstats fetch -q --depth 1 https://github.com/MannLabs/alphapeptstats cfcaf9092a3b45b701d24519ac5be031032f5b06 && git -C src/alphapeptstats checkout -q --detach FETCH_HEAD && git -C src/alphapeptstats rev-parse HEAD` → exit 0, printed `cfcaf9092a3b45b701d24519ac5be031032f5b06`.
  - Read-only inspection only: `ls`, `find`, `grep`, `rg`, `nl -ba`, `sed -n`, `python3 -c` (to read a notebook's cells).
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

In alphapeptstats the "workflow" is a Streamlit GUI (import → data overview → preprocessing → analysis → results) plus a programmatic `DataSet` API, and the only CLI entry point launches the GUI. The tool ships a Docker image and a session save/load mechanism, but has no configuration-file batch run, no workflow-manager integration, and no flag-gated extended-test suite. All three workflow criteria are judged ✗: version and parameters are recorded but random seeds are not, reproducibility of a full rerun is not demonstrated by a test, and the end-to-end tests are neither flag-gated nor documented as extended tests.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| WRK-REP-RECORD | ✗ | Tool version and parameters are recorded, but random seeds are not recorded with the results. See 1. |
| WRK-REP-RERUN | ✗ | Deterministic step tests exist, but no test or documented procedure reruns the workflow to show identical results. See 2. |
| WRK-STD-EXTTEST | ✗ | Example-data tests exist, but they are not flag-gated extended tests and their conditions are not documented. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| full run without interaction, from a configuration file | not found | |
| container image (Docker, Apptainer) | found | [Dockerfile](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/Dockerfile#L1-L27), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/README.md#L81-L94) |
| pre-execution parameter validation | unclear | validation code exists but is undocumented as a pre-execution step; see note |
| re-entry or restart from any step | unclear | session save/load exists but no arbitrary module order / per-step restart; see note |
| workflow manager integration (Nextflow, Snakemake) | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| programmatic scripted workflow (library API / notebook) | [DataSet API](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L52-L110), [docs](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L6-L20) |

# Details

## 1. WRK-REP-RECORD: Tool version, parameters and random seeds recorded with the results

The tool records its version and the analysis/preprocessing parameters, but not the random seeds used by randomised steps.

Tool version: the package version is `__version__ = "0.7.2"` and is written into the saved-session metadata, together with a timestamp, by `SessionManager.save`. On load, a mismatch between the saved version and the current version raises a warning. The version is also displayed in the sidebar.

- [alphastats/__init__.py](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/__init__.py#L1) — `__version__ = "0.7.2"`
- [session_manager.py](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/session_manager.py#L93-L107) — `VERSION` and `TIMESTAMP` written into saved-session metadata
- [session_manager.py](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/session_manager.py#L126-L135) — version-mismatch warning on load
- [ui_helper.py](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/ui_helper.py#L33-L35) — version shown in the sidebar

Parameters: each saved analysis stores its `PARAMETERS`, and a "Download analysis info" button exports analysis parameters plus the preprocessing dictionary as CSV. Preprocessing parameters are stored in `DataSet.preprocessing_info`.

- [analysis_helper.py](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis_helper.py#L210-L234) — analysis parameters plus preprocessing info written to a downloadable CSV
- [analysis_helper.py](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis_helper.py#L237-L249) — `PARAMETERS` stored with each saved analysis
- [preprocessing.py](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L63-L88) — `init_preprocessing_info` records the preprocessing state

Random seeds: the randomised steps fix seeds as literals, but those seed values are not written into `preprocessing_info`, the saved analyses, or the analysis-info download. Random-forest imputation and quantile normalisation hardcode `random_state=0`, and the multicova permutation uses a default `seed=42`.

- [preprocessing.py](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L216-L223) — random-forest imputation with `random_state=0`
- [preprocessing.py](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L267-L269) — quantile normalisation with `random_state=0`
- [multicova.py](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/multicova/multicova.py#L58-L66) — `permutate_vars` with default `seed=42`

Because version and parameters are recorded but random seeds are not, the criterion is only half met → ✗.

## 2. WRK-REP-RERUN: Rerunning gives identical results, shown by a test or documented procedure

The tool has deterministic correctness tests for individual preprocessing steps that assert exact expected matrices (z-score, quantile, linear, VST) on fixed small inputs; the quantile and random-forest paths are deterministic because they fix `random_state=0`. The CI runs `coverage run -m pytest` and executes the getting-started notebook with `--nbmake`. However, no test reruns the whole workflow (import → preprocess → analysis) with the same inputs and parameters and asserts identical results, and no documented procedure describes such a rerun.

- [test_dataset.py](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L251-L285) — normalisation correctness tests against expected matrices
- [preprocessing.py](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L216-L223) and [preprocessing.py](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L267-L269) — fixed `random_state=0`
- [build_and_test.yml](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/.github/workflows/build_and_test.yml#L52-L62) — CI runs pytest and nbmake on the notebooks

What is met (G5.5): correctness tests run on fixed inputs with deterministic seeds. What is missing: a test or documented procedure that reruns the workflow and shows identical results. → ✗.

## 3. WRK-STD-EXTTEST: End-to-end tests run the workflow on example data

The GUI tests drive individual pages (import, data overview, preprocessing) on the example data in `testfiles/`, and the CI executes `nbs/getting_started.ipynb`, which runs import → DataSet creation → preprocessing → plotting on MaxQuant example data. There is, however, no single end-to-end test that walks the full workflow, no extended-test suite switched on by a flag (G5.10), and no `CONTRIBUTING.md` or `tests/README.md` describing the conditions needed to run such tests (G5.12).

- [test_02_import_data.py](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/gui/test_02_import_data.py#L56-L104) — import page on MaxQuant example data
- [test_04_preprocessing.py](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/gui/test_04_preprocessing.py#L34-L48) — preprocessing and reset on AlphaPept example data
- [test_upload_custom_analysis.py](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/gui/utils/test_upload_custom_analysis.py#L203-L232) — "full workflow" test, but for the custom-analysis upload feature, not the import→preprocess→analysis pipeline
- [build_and_test.yml](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/.github/workflows/build_and_test.yml#L52-L62) — CI runs pytest and nbmake, no extended-test flag

A search for `EXTENDED_TESTS`, `CONTRIBUTING.md`, and `tests/README.md` found none. What is met: example-data runs of GUI pages and of the getting-started notebook. What is missing: a flag-gated extended-test suite (G5.10) and developer documentation of extended-test conditions (G5.12), plus a single full-workflow end-to-end test. → ✗.

# Defects noticed

- `CLAUDE.md` contains guidance addressed to an AI coding agent (Claude Code) — how to run tests, set up development, and "Only when asked: Include integration tests", "Only when asked: Test both API and GUI interfaces". Per the review rules such instructions were not followed. [CLAUDE.md](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/CLAUDE.md#L1-L30)

# Not run

- Nothing was installed, built or executed. Tests, notebooks and scripts were read, not run; all evidence is source-traced.
- The GUI pages were not launched; their behaviour is judged from the page code and from the `AppTest`-based tests that exercise them.
