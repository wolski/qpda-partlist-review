---
title: "alphapeptstats — Workflow: adversary review"
author: "unattended qpda-adversary run (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: alphapeptstats
  part: workflow
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: WRK-REP-RECORD
      outcome: "confirmed"
      reason: "Seeds are hardcoded and are not written to saved sessions, saved analyses or downloaded results, so the criterion (version, parameters and random seeds) is not fully met. See 1."
    - criterion: WRK-REP-RERUN
      outcome: "confirmed"
      reason: "No test or documented procedure asserts rerun identity; CI runs pytest and nbmake without any rerun-identity check. See 2."
    - criterion: WRK-STD-EXTTEST
      outcome: "confirmed"
      reason: "Notebook tests run the workflow on example data in CI but are not flag-gated (G5.10) and their run conditions are undocumented (G5.12). See 3."
  feature_checks:
    - label: container image (Docker, Apptainer)
      outcome: "confirmed"
      reason: "The Dockerfile builds the Streamlit GUI image with entrypoint `alphastats gui`, and README documents `mannlabs/alphastats:latest`. See 4."
    - label: pre-execution parameter validation
      outcome: "confirmed"
      reason: "do_analysis runs `_nan_check`/`_pre_analysis_check`, the group1!=group2 check exists, and the `_validate_perform` decorator validates inputs and outputs. See 5."
    - label: re-entry or restart from any step
      outcome: "confirmed"
      reason: "SessionManager.save/load persists the GUI session state; the Home page has a load UI and the sidebar a save button. See 6."
    - label: "scripted full workflow via the Python API"
      outcome: "confirmed"
      reason: "liu_2019.ipynb runs MaxQuantLoader/DataSet/preprocess/plot_volcano end-to-end, README documents the Python API, and the label is neutral and not covered by an existing row. See 7."
  not_run:
    - "The tool, its tests, its CI workflows and its notebooks were not executed (read-only adversary review); CI behaviour of the notebook tests is read from .github/workflows/build_and_test.yml, not observed."
    - "Whether the published Docker image `mannlabs/alphastats` corresponds to the Dockerfile at this commit could not be verified (no network access beyond cloning the repository)."
    - "Runtime behaviour of saving/loading a session in the Streamlit app (that a loaded session truly restores the app at any workflow step) was not verified by execution."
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

# Method

- Components cloned: alphapeptstats at cfcaf9092a3b45b701d24519ac5be031032f5b06 (verified via `git -C src/alphapeptstats rev-parse HEAD`).
- Session read: the checked session is a pi JSONL session (pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8). It cloned the repo at the pinned SHA, then opened the files cited in the report with line numbers (`nl -ba` / `read` / `grep -n`): Dockerfile, README.md, docs/workflow_example.rst, pyproject.toml, alphastats/cli.py, alphastats/gui/gui.py, alphastats/gui/utils/{session_manager.py,analysis.py,analysis_helper.py,state_keys.py,ui_helper.py,result.py}, alphastats/gui/pages_/{01_Home.py,07_Results.py,05_Analysis.py}, alphastats/dataset/{preprocessing.py,dataset.py}, alphastats/tl/differential_expression_analysis.py, alphastats/multicova/multicova.py, alphastats/plots/dimensionality_reduction.py, tests/gui/{conftest.py,test_04_preprocessing.py,test_03_data_overview.py,test_analysis_helper.py,test_result.py}, tests/tl/test_differential_expression_analysis.py, .github/workflows/build_and_test.yml, nbs/{liu_2019.ipynb,getting_started.ipynb}. It also ran repository-wide greps for nextflow/snakemake/apptainer/singularity, seed, config, reproducibility/determinism terms, and a `find` for CONTRIBUTING/tests-README/DEVELOP. No tool code was installed or executed; notebook files were only inspected as JSON.
- Prompt check: passed, quoted from input/prompt_check.txt ("passed: the session's first user message equals the rendered prompt").

# Headline

All three report verdicts (WRK-REP-RECORD, WRK-REP-RERUN, WRK-STD-EXTTEST) are ✗ and each is confirmed by the evidence at the pinned commit; no verdict is disputed. All three found features (container image, pre-execution parameter validation, re-entry/restart) and the one proposed new feature (scripted full workflow via the Python API) are confirmed; there are no false claims.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| WRK-REP-RECORD | ✗ | confirmed | Seeds are hardcoded/absent from saved state and not recorded with results. See 1. |
| WRK-REP-RERUN | ✗ | confirmed | No test or documented procedure shows identical reruns. See 2. |
| WRK-STD-EXTTEST | ✗ | confirmed | End-to-end notebook tests exist in CI but fail G5.10/G5.12. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| container image (Docker, Apptainer) | confirmed | Dockerfile builds the GUI image, README documents the image name. See 4. |
| pre-execution parameter validation | confirmed | do_analysis checks and `_validate_perform` decorator exist as described. See 5. |
| re-entry or restart from any step | confirmed | SessionManager save/load plus Home-page load and sidebar save UI. See 6. |
| scripted full workflow via the Python API | confirmed | Notebook runs the Python API end-to-end; neutral, non-duplicate label. See 7. |

# Details

## 1. WRK-REP-RECORD: version and parameters recorded, seeds not

The criterion (WRK-REP-RECORD) requires tool version, parameters *and* random seeds to be recorded with the results. The report claims only the first two are. At the pinned commit this holds.

Version and parameters are recorded: `SessionManager.save` writes a metadata dict with `__version__` and a timestamp alongside the pickled session state ([session_manager.py L93-L100](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/session_manager.py#L93-L100)), and a load-time version mismatch is warned about ([L126-L135](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/session_manager.py#L126-L135)). The saved state includes `SAVED_ANALYSES` ([state_keys.py L21](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/state_keys.py#L21-L21)); each saved analysis stores result, method and parameters ([analysis_helper.py L237-L252](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis_helper.py#L237-L252)); the Results page displays the stored parameters ([07_Results.py L30-L38](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/pages_/07_Results.py#L30-L38)).

Seeds are not recorded. I searched the whole tree (`.py`, notebooks, docs) for `seed`/`random_state`. Randomness exists only as fixed internal values: imputation and quantile normalisation use `random_state=0` ([preprocessing.py L218, L268](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L218-L268)), UMAP uses `random_state=0` ([dimensionality_reduction.py L136](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/plots/dimensionality_reduction.py#L136-L136)), and multicova takes a `seed` argument defaulting to 42 ([multicova.py L58, L648](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/multicova/multicova.py#L58-L58)). None of these is written into the saved session metadata, the saved analyses, the preprocessing info dict, or a downloaded result. No counter-evidence was found.

## 2. WRK-REP-RERUN: no test or documented procedure for identical reruns

The criterion (WRK-REP-RERUN) requires that rerunning with the same inputs and parameters gives identical results, shown by a test or documented procedure. The report finds none; I confirm.

The CI workflow runs the pytest suite and executes the notebooks with `pytest --nbmake` ([build_and_test.yml L52-L62](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/.github/workflows/build_and_test.yml#L52-L62)), but nbmake only fails on a raising cell; it does not compare outputs across reruns. A repository-wide grep for reproducibility/determinism/rerun/identical terms returns only `st.rerun()` Streamlit calls and unrelated text, not any test or procedure asserting rerun identity. The design favours determinism (fixed `random_state=0`, `seed=42` defaults) but the criterion explicitly requires the identity to be shown by a test or documented procedure, and none exists.

## 3. WRK-STD-EXTTEST: end-to-end tests exist but G5.10/G5.12 not met

The criterion statement (end-to-end tests run the workflow on example data) is met: `nbs/liu_2019.ipynb` loads `testfiles/maxquant/proteinGroups.txt` with `MaxQuantLoader` and builds a `DataSet` ([L84-L97](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/nbs/liu_2019.ipynb#L84-L97)), preprocesses with quantile normalisation and kNN imputation ([L137-L145](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/nbs/liu_2019.ipynb#L137-L145)), and runs a two-group volcano analysis ([L217-L226](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/nbs/liu_2019.ipynb#L217-L226)); CI executes the notebooks as tests via `pytest --nbmake` ([build_and_test.yml L57-L62](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/.github/workflows/build_and_test.yml#L57-L62)).

But the attached standards are not met. G5.10 requires extended tests be switched on by flags; here the notebooks run unconditionally in every CI job, and `ramus_2016.ipynb` is excluded by a hardcoded `grep -v` with only a `# TODO add the excluded notebook` comment ([build_and_test.yml L59-L62](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/.github/workflows/build_and_test.yml#L59-L62)). G5.12 requires test-run conditions be described in developer documentation; there is no `CONTRIBUTING.md`, `tests/README.md` or `DEVELOP*` file, and neither the README contribution section nor `docs/` describes the test setup. The verdict ✗ is supported.

## 4. container image (Docker, Apptainer): confirmed

`Dockerfile` builds the Streamlit GUI image: it copies the package and `requirements.txt`, `pip install .`, sets `STATE_SAVE_FOLDER_PATH`, exposes 8501 and sets `ENTRYPOINT ["alphastats", "gui"]` ([Dockerfile L1-L27](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/Dockerfile#L1-L27)). README § Docker version documents running `mannlabs/alphastats:latest` ([README.md L81-L94](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/README.md#L81-L94)). The label says "container image (Docker, Apptainer)"; the report only claims Docker, which is present. No Apptainer/Singularity support exists, but the label is satisfied by the Docker container image.

## 5. pre-execution parameter validation: confirmed

`AnalysisComponent.do_analysis` runs `self._nan_check()` and `self._pre_analysis_check()` inside a try/except before `self._do_analysis()` ([analysis.py L69-L87](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis.py#L69-L87)); the docstring documents these "upfront method-dependent checks" ([L74-L78](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis.py#L74-L78)). `AbstractGroupCompareAnalysis._pre_analysis_check` raises when group1 equals group2 ([analysis.py L182-L192](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis.py#L182-L192)). The DEA framework's `_validate_perform` decorator wraps `perform` in `_validate_input` and `_validate_output` ([differential_expression_analysis.py L35-L46](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/tl/differential_expression_analysis.py#L35-L46)), with the validation docstrings at [L107-L147](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/tl/differential_expression_analysis.py#L107-L147). The feature is as described.

## 6. re-entry or restart from any step: confirmed

`SessionManager.save` writes the full session state (only `StateKeys` keys) to a cloudpickle file, and `load` restores it (with a version-mismatch warning) ([session_manager.py L80-L153](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/session_manager.py#L80-L153)); the class and load docstrings are at [L41-L53](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/session_manager.py#L41-L53) and [L109-L113](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/session_manager.py#L109-L113). The Home page offers a "Load previous session" section with a selectbox and Load button ([01_Home.py L56-L82](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/pages_/01_Home.py#L56-L82)), and the sidebar has a "Save session" button ([ui_helper.py L15-L31](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/ui_helper.py#L15-L31)). The report also correctly notes in its "Not run" that restoring at *any* workflow step was not verified by execution; the feature claim rests on the code paths, which are present.

## 7. scripted full workflow via the Python API: confirmed

`nbs/liu_2019.ipynb` demonstrates the Python API end-to-end: `alphastats.loader.MaxQuantLoader` + `DataSet` ([L84-L97](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/nbs/liu_2019.ipynb#L84-L97)), `dataset.preprocess(...)` ([L137-L145](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/nbs/liu_2019.ipynb#L137-L145)), and `dataset.plot_volcano(...)` ([L217-L226](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/nbs/liu_2019.ipynb#L217-L226)). README documents the package being importable into any script or notebook ([README.md L77-L78](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/README.md#L77-L78)). The label "scripted full workflow via the Python API" is neutral and descriptive. It is not covered by any existing workflow row (the "full run without interaction, from a configuration file" row is about a config file, which the report correctly marks not found; this feature is a scripted Python API, not a config file). Not a duplicate.

# Not run

- The tool, its tests, its CI workflows and its notebooks were never executed (read-only adversary review); CI behaviour of the notebook tests is read from `.github/workflows/build_and_test.yml`, not observed.
- Whether the published Docker image `mannlabs/alphastats` corresponds to the Dockerfile at this commit could not be verified (no network access beyond cloning the repository).
- Runtime behaviour of saving/loading a session in the Streamlit app (that a loaded session truly restores the app at any workflow step) was not verified by execution.
