---
title: "alphapeptstats — Workflow: adversary review"
author: "wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: alphapeptstats
  part: workflow
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: WRK-REP-RECORD
      outcome: "confirmed"
      reason: "Version and parameters are recorded, but no seed is written to preprocessing_info, saved analyses or the analysis-info download; seeds are hardcoded literals in the code. See 1."
    - criterion: WRK-REP-RERUN
      outcome: "confirmed"
      reason: "Per-step correctness tests exist, but no test or documented procedure reruns the full workflow and asserts identical results; no mention of reproducibility anywhere in docs or tests. See 2."
    - criterion: WRK-STD-EXTTEST
      outcome: "confirmed"
      reason: "No flag-gated extended-test suite and no CONTRIBUTING.md or tests/README.md exist; the notebook and GUI-page tests run parts of the workflow, not the full workflow end-to-end. See 3."
  feature_checks:
    - label: container image (Docker, Apptainer)
      outcome: "confirmed"
      reason: "Dockerfile with ENTRYPOINT [\"alphastats\",\"gui\"] exists at the pinned commit and README documents running the published Docker image. See 4."
    - label: programmatic scripted workflow (library API / notebook)
      outcome: "confirmed"
      reason: "DataSet class with preprocess/diff_expression_analysis/plot methods exists, getting_started.ipynb scripts the workflow, and no existing part row covers a library API/notebook route. See 5."
  not_run:
    - "The tool was not installed or executed; all checks are source-traced at the pinned commit, as the report's own Not run section states."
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

- Components cloned: alphapeptstats at `cfcaf9092a3b45b701d24519ac5be031032f5b06`
- Session read: the session (pi, DeepSeek-V4-Flash-DSpark) cloned the repo, then read README.md, cli.py, pyproject.toml, docs (Introduction.md, import_data.md, data_preprocessing.md, workflow_example.rst), dataset.py, preprocessing.py, gui.py, AlphaPeptStats.py, session_manager.py, analysis_helper.py, analysis.py, state_keys.py, state_utils.py, ui_helper.py, preprocessing_helper.py, pages 01/04/05/07, the getting_started notebook (via python3 JSON parsing), CLAUDE.md, Dockerfile, build_and_test.yml, publish_docker_image.yml, tests/test_dataset.py, tests/gui/test_02_import_data.py, test_03_data_overview.py, test_04_preprocessing.py, test_result.py, test_analysis_helper.py, conftest.py, test_upload_custom_analysis.py, test_session_manager.py, requirements_dev.txt; ran greps for seeds, nextflow/snakemake, EXTENDED_TESTS, config-file handling, CONTRIBUTING/README; wrote and edited report.md; parsed its YAML with python3/ruby. No tool code was installed or executed.
- Prompt check: "passed: the session's first user message equals the rendered prompt"

# Headline

All three verdicts are confirmed and both checked features (one found, one new) are confirmed; no false feature claims were found. Every cited evidence link opens at the pinned commit and shows the claimed code. The only immaterial imprecision noted: the defect summary quotes CLAUDE.md lines 141–142 ("Only when asked: ...") while citing range L1–L30, which contains the file's purpose statement but not those two lines.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| WRK-REP-RECORD | ✗ | confirmed | Version/parameters recorded; no seed recorded anywhere in saved state, analysis info or preprocessing_info. See 1. |
| WRK-REP-RERUN | ✗ | confirmed | No test or documented procedure reruns the workflow to show identical results; determinism is only implicit via hardcoded seeds. See 2. |
| WRK-STD-EXTTEST | ✗ | confirmed | No flag-gated extended tests (G5.10) and no CONTRIBUTING.md / tests/README.md (G5.12); no single end-to-end workflow test. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| container image (Docker, Apptainer) | confirmed | Dockerfile and README Docker section exist and say what the label claims. See 4. |
| programmatic scripted workflow (library API / notebook) | confirmed | DataSet API and getting_started.ipynb exist and are documented; label is neutral and not covered by an existing row. See 5. |

# Details

## 1. WRK-REP-RECORD: version and parameters recorded, seeds not

I re-checked every cited range. `__version__ = "0.7.2"` is at `alphastats/__init__.py:1`; `SessionManager.save` writes `VERSION` and `TIMESTAMP` into the saved-session metadata (L93–107) and `load` warns on version mismatch (L126–135); the sidebar shows the version (`ui_helper.py:35`); the "Download analysis info" button exports analysis parameters plus preprocessing info (`analysis_helper.py:210–234`); each saved analysis stores `PARAMETERS` (`analysis_helper.py:237–252`); `init_preprocessing_info` records the preprocessing state (`preprocessing.py:63–88`). The randomised steps hardcode their seeds: `random_state=0` in random-forest imputation (`preprocessing.py:216–223`) and quantile normalisation (`preprocessing.py:267–269`), and `permutate_vars(X, n_rand, seed=42)` in `multicova.py:58–66`. I searched for counter-evidence: `grep -rn "seed"` over `alphastats/dataset/`, `alphastats/gui/` and `alphastats/statistics/` (Python files only) finds no seed recorded with any result, and no seed appears in `docs/`, the README or the notebooks. Multicova is not even wired into the GUI (only a TODO comment mentions it). The report's claim that seeds are not recorded with results holds, so ✗ is supported.

- [__init__.py](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/__init__.py#L1)
- [session_manager.py](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/session_manager.py#L93-L107)
- [analysis_helper.py](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis_helper.py#L210-L252)
- [preprocessing.py](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L216-L223)
- [multicova.py](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/multicova/multicova.py#L58-L66)

## 2. WRK-REP-RERUN: no workflow-level rerun demonstration

The cited test range `tests/test_dataset.py` L251–285 does show exact-matrix correctness tests for z-score, quantile and linear normalisation on fixed 3-column inputs (the VST test the prose also names sits at L287–298, just past the cited range — immaterial). The CI workflow runs `coverage run -m pytest` and `pytest --nbmake` on the notebooks excluding `ramus_2016.ipynb` (`build_and_test.yml` L52–62), as claimed. I searched for counter-evidence: no test reruns a workflow twice and compares results, and `grep -rni "reproduc|identical results|deterministic|rerun|re-run"` over docs, README and tests finds nothing. The per-step expected-matrix tests are correctness tests (partially G5.5), not a demonstration that rerunning the workflow with the same inputs and parameters gives identical results. ✗ is supported.

- [test_dataset.py](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L251-L298)
- [build_and_test.yml](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/.github/workflows/build_and_test.yml#L52-L62)

## 3. WRK-STD-EXTTEST: no flag-gated extended tests, no developer docs for them

I verified each cited range: `tests/gui/test_02_import_data.py` L56–104 drives the import page on the MaxQuant example files and asserts dataset shape/software; `tests/gui/test_04_preprocessing.py` L34–48 runs preprocess and reset on AlphaPept example data; `tests/gui/utils/test_upload_custom_analysis.py` L203–232 is indeed a `test_full_workflow` for the custom-analysis upload feature only, not the import→preprocess→analysis pipeline. I confirmed the absences the report claims: no `CONTRIBUTING.md`, no `tests/README.md` (find found neither), no `EXTENDED_TESTS` or similar flag in tests or `pyproject.toml`, and `build_and_test.yml` contains no extended-test flag. The getting-started notebook (read via its JSON) runs import → DataSet → preprocessing → plotting, but not differential expression, so it does not walk the full documented workflow either. ✗ is supported.

- [test_02_import_data.py](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/gui/test_02_import_data.py#L56-L104)
- [test_04_preprocessing.py](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/gui/test_04_preprocessing.py#L34-L48)
- [test_upload_custom_analysis.py](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/gui/utils/test_upload_custom_analysis.py#L203-L232)
- [build_and_test.yml](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/.github/workflows/build_and_test.yml#L52-L62)

## 4. Feature: container image (Docker, Apptainer)

The Dockerfile is 27 lines: python:3.9-slim base, installs the package, `EXPOSE 8501`, healthcheck, and `ENTRYPOINT ["alphastats", "gui"]` on line 27 — matching the report's implementation claim. README L81–94 contains the "Docker version" section with `docker run ... mannlabs/alphastats:latest`. `publish_docker_image.yml` exists. The evidence lines show what the label says. (Apptainer is not mentioned, but the label's "(Docker, Apptainer)" is the row name from the part list, not a claim that both are present.) Confirmed.

- [Dockerfile](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/Dockerfile#L1-L27)
- [README.md](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/README.md#L81-L94)

## 5. New feature: programmatic scripted workflow (library API / notebook)

`DataSet.__init__` (dataset.py L51–110) takes a loader and metadata and builds the harmonised matrix; `preprocess` (L170), `diff_expression_analysis` (L224) and the `plot_*` methods (L279 ff.) exist on the class, matching the claimed implementation. `docs/import_data.md` L6–20 shows the programmatic DataSet construction. `nbs/getting_started.ipynb` scripts import → preprocessing → plotting through the API. The label is neutral. No existing row covers a library API / notebook route: "full run without interaction, from a configuration file" is a config-file batch run (not found), and the other rows concern the GUI, containers and workflow managers. Not a duplicate. Confirmed.

- [dataset.py](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L52-L110)
- [import_data.md](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L6-L20)

Minor note on the report's Defects noticed: CLAUDE.md L1–30 does state it "provides guidance to Claude Code" and lists development commands, but the two quoted phrases ("Only when asked: Include integration tests", "Only when asked: Test both API and GUI interfaces") are at L141–142, outside the cited L1–L30 range. The defect itself is real; only the anchor range is slightly short.

# Not run

- The tool was not installed or executed; all checks are source-traced at the pinned commit, as the report's own Not run section states.