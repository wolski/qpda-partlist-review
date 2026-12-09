---
title: "alphapeptstats — Workflow: AI-assisted part review"
author: "unattended qpda-review run (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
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
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: WRK-REP-RECORD
      verdict: "✗"
      reason: "Tool version and analysis parameters are recorded with saved sessions and saved analyses, but random seeds are not recorded with the results. See 1."
    - criterion: WRK-REP-RERUN
      verdict: "✗"
      reason: "No test or documented procedure shows that rerunning with the same inputs and parameters gives identical results. See 2."
    - criterion: WRK-STD-EXTTEST
      verdict: "✗"
      reason: "End-to-end notebook tests on bundled example data run in CI, but the cited standards G5.10 and G5.12 are not met (no flag-gated extended tests, one notebook excluded without documented reason, no developer documentation of test conditions). See 3."
  features:
    - label: full run without interaction, from a configuration file
      status: "not found"
    - label: container image (Docker, Apptainer)
      status: "found"
      implementation: "Dockerfile building the Streamlit GUI image; entrypoint `alphastats gui`; published as `mannlabs/alphastats`"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/Dockerfile#L1-L27"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/README.md#L81-L94"
    - label: pre-execution parameter validation
      status: "found"
      implementation: "`AnalysisComponent.do_analysis` runs `_nan_check` and `_pre_analysis_check` (e.g. group1 != group2) before `_do_analysis`; the DEA framework's `_validate_perform` decorator validates inputs and outputs of every test"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis.py#L69-L105 and https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis.py#L182-L192 and https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/tl/differential_expression_analysis.py#L35-L46"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis.py#L74-L78 and https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/tl/differential_expression_analysis.py#L107-L147"
    - label: re-entry or restart from any step
      status: "found"
      implementation: "`SessionManager.save` / `SessionManager.load` persist the full GUI session state (dataset, preprocessing workflow, saved analyses) to a cloudpickle file; the Home page offers a 'Load previous session' UI and the sidebar a 'Save session' button"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/session_manager.py#L80-L153 and https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/pages_/01_Home.py#L56-L82 and https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/ui_helper.py#L15-L31"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/session_manager.py#L41-L53 and https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/session_manager.py#L109-L113"
    - label: workflow manager integration (Nextflow, Snakemake)
      status: "not found"
  new_features:
    - label: "scripted full workflow via the Python API"
      implementation: "Python API (`alphastats.loader.*Loader`, `DataSet`, `DataSet.preprocess`, `DataSet.plot_volcano`), demonstrated end-to-end in the notebooks `nbs/liu_2019.ipynb` and `nbs/getting_started.ipynb`"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/nbs/liu_2019.ipynb#L84-L97 and https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/nbs/liu_2019.ipynb#L137-L145 and https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/nbs/liu_2019.ipynb#L217-L226"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/README.md#L77-L78"
  defects: []
  not_run:
    - "The tool, its tests, its CI workflows and its notebooks were never executed (read-only review); CI behaviour of the notebook tests is read from .github/workflows/build_and_test.yml, not observed."
    - "docs/workflow_mq.html (the embedded rendered workflow example referenced by docs/workflow_example.rst) was not inspected in detail; it is a static HTML export."
    - "Runtime behaviour of saving/loading a session in the Streamlit app (that a loaded session truly restores the app at any workflow step) was not verified by execution; the verdict rests on reading session_manager.py and the Home page code."
    - "Whether the published Docker image `mannlabs/alphastats` corresponds to the Dockerfile at this commit could not be checked (no network access beyond cloning the repository)."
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

qpda-review, from local plugin at <repository>/skills/qpda-review (commit not recorded).

# Method

- Components cloned: alphapeptstats at cfcaf9092a3b45b701d24519ac5be031032f5b06 (verified via `git -C src/alphapeptstats rev-parse HEAD`).
- Commands run, verbatim, with their exit status:
  - `git init -q src/alphapeptstats && git -C src/alphapeptstats fetch -q --depth 1 https://github.com/MannLabs/alphapeptstats cfcaf9092a3b45b701d24519ac5be031032f5b06 && git -C src/alphapeptstats checkout -q --detach FETCH_HEAD && git -C src/alphapeptstats rev-parse HEAD` — exit 0
  - `ls alphastats docs tests` — exit 0
  - `nl -ba alphastats/cli.py | head -120` — exit 0
  - `nl -ba Dockerfile && wc -l alphastats/cli.py README.md docs/workflow_example.rst` — exit 0
  - `nl -ba README.md` — exit 0
  - `cat docs/workflow_example.rst && ls alphastats/gui/pages_ alphastats/gui/utils alphastats/tl tests/gui tests/pl tests/tl && grep -n scripts pyproject.toml` — exit 0
  - `grep -rni "nextflow\|snakemake\|apptainer\|singularity" --include="*" . | head; grep -rni "seed" -l alphastats | head` — exit 0 (no Nextflow/Snakemake/Apptainer match; single seed hit in multicova)
  - `sed -n '40,70p' pyproject.toml && ls alphastats/gui/pages_ alphastats/gui/utils alphastats/pl tests/gui` — exit 0
  - `grep -rn "seed" alphastats/multicova/multicova.py | head` — exit 0
  - `nl -ba tests/gui/conftest.py` — exit 0
  - `nl -ba alphastats/gui/utils/session_manager.py` — exit 0
  - `nl -ba tests/gui/test_analysis_helper.py && nl -ba tests/gui/test_result.py` — exit 0
  - `nl -ba tests/gui/test_04_preprocessing.py tests/gui/test_03_data_overview.py` — exit 1 (BSD `nl` rejects multiple file operands; files then read individually)
  - `read tests/gui/test_04_preprocessing.py`, `read tests/gui/test_03_data_overview.py` — exit 0
  - `nl -ba alphastats/gui/pages_/05_Analysis.py` (via read) — exit 0
  - `ls nbs && nl -ba tests/tl/test_differential_expression_analysis.py | head -60` — exit 0
  - `grep -n "_validate_perform\|def validate\|validate" alphastats/tl/differential_expression_analysis.py | head -30` — exit 0
  - `grep -n "def gather_parameters_and_do_analysis" -A 60 alphastats/gui/utils/analysis_helper.py` — exit 0
  - `grep -n "def do_analysis\|return" alphastats/gui/utils/analysis.py | head -40 && grep -n "class \|def " alphastats/gui/utils/analysis.py | head -40` — exit 0
  - `nl -ba alphastats/gui/utils/analysis.py | sed -n '55,210p'` — exit 0
  - `nl -ba docs/Introduction.md | head -80 && grep -rn "testing\|pytest\|contribut" docs/ README.md | head` — exit 0
  - `grep -rni "config\|yaml\|command.line\|non-interactive\|script" README.md docs/*.md docs/*.rst docs/index.rst | grep -vi "configurable" | head -30` — exit 0
  - `nl -ba .github/workflows/build_and_test.yml | head -100` — exit 0
  - `python3 -c "import json; ..."` on `nbs/getting_started.ipynb` and `nbs/liu_2019.ipynb` (read-only inspection of notebook cells) — exit 0
  - `find . -iname "*contribut*" -o -iname "*test*readme*" -o -iname "DEVELOP*" | grep -v ".git/"; ls testfiles; grep -rn "nbmake\|extended" README.md docs -r` — exit 0
  - `nl -ba alphastats/gui/utils/ui_helper.py | sed -n '1,45p' && nl -ba alphastats/gui/utils/analysis_helper.py | sed -n '215,260p'` — exit 0
  - `nl -ba alphastats/gui/pages_/07_Results.py | sed -n '25,60p' && nl -ba nbs/liu_2019.ipynb | sed -n '80,100p;130,150p;210,230p'` — exit 0
  - `grep -rn "Save session\|session_manager.save\|\.save(" alphastats/gui --include="*.py" | head` — exit 0
  - `grep -n "MaxQuantLoader\|dataset.preprocess\|plot_volcano\|plot_intensity" nbs/liu_2019.ipynb && wc -l nbs/liu_2019.ipynb nbs/getting_started.ipynb` — exit 0
  - `nl -ba alphastats/gui/utils/state_keys.py | sed -n '100,135p' && grep -n "SavedAnalysisKeys\|def _save\|save" alphastats/gui/utils/analysis_helper.py | head -20` — exit 0
  - `grep -n "version\|__version__\|parameters\|preprocessing_info" alphastats/gui/utils/result.py alphastats/gui/pages_/07_Results.py | head -30` — exit 0
  - `nl -ba alphastats/gui/utils/state_keys.py | sed -n '1,100p' | grep -n ...` and `grep -n "preprocessing_info" alphastats/dataset/dataset.py | head && grep -rn "random_state\|seed" alphastats/dataset/dataset.py alphastats/gui/utils/analysis.py | head` — exit 0
  - `grep -n "def init_preprocessing_info\|def \|random_state\|seed" alphastats/dataset/preprocessing.py | head -40` — exit 0
  - `read alphastats/dataset/preprocessing.py` (lines 40–134) — exit 0
  - `nl -ba alphastats/gui/pages_/01_Home.py | sed -n '50,95p'` and `nl -ba alphastats/tl/differential_expression_analysis.py | sed -n '30,50p;100,180p'` — exit 0
  - `grep -n "def test_page_04_runs_preprocessreset_alphapept" -A 14 tests/gui/test_04_preprocessing.py && grep -n "def create_dataset_alphapept" -A 12 tests/gui/conftest.py` — exit 0
  - `grep -m1 '"version"' .../pi-coding-agent/package.json; date -u +%Y-%m-%d` — exit 0
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

AlphaPeptStats runs its workflow through a Streamlit GUI (import → preprocessing → analysis → results), through a Python API, and via a Docker container; there is no configuration-file-driven non-interactive run and no workflow-manager integration. The picture is mixed: the tool has a Docker image, documented pre-execution parameter validation, session save/restore for re-entry, and CI-executed end-to-end notebook tests on bundled example data, but it does not record random seeds with results, provides no test or documented procedure for identical reruns, and its end-to-end test setup does not meet the cited rOpenSci standards on extended-test flagging and developer documentation.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| WRK-REP-RECORD | ✗ | Version and parameters are recorded with saved sessions and saved analyses, but random seeds are not recorded with the results. See 1. |
| WRK-REP-RERUN | ✗ | No test or documented procedure shows that rerunning with the same inputs and parameters gives identical results. See 2. |
| WRK-STD-EXTTEST | ✗ | End-to-end notebook tests on bundled example data run in CI, but the cited standards G5.10/G5.12 are not met. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| full run without interaction, from a configuration file | not found | |
| container image (Docker, Apptainer) | found | [Dockerfile](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/Dockerfile#L1-L27), [README § Docker version](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/README.md#L81-L94) |
| pre-execution parameter validation | found | [`AnalysisComponent.do_analysis` checks](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis.py#L69-L105), [group-compare check](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis.py#L182-L192), [`_validate_perform` decorator](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/tl/differential_expression_analysis.py#L35-L46) |
| re-entry or restart from any step | found | [`SessionManager.save`/`load`](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/session_manager.py#L80-L153), [Home-page load UI](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/pages_/01_Home.py#L56-L82), [sidebar save button](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/ui_helper.py#L15-L31) |
| workflow manager integration (Nextflow, Snakemake) | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| scripted full workflow via the Python API | [Python API workflow in `nbs/liu_2019.ipynb`](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/nbs/liu_2019.ipynb#L84-L97), documented in [README](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/README.md#L77-L78) |

# Details

## 1. WRK-REP-RECORD: version and parameters recorded, seeds not

What is recorded: `SessionManager.save` writes the full session state to a cloudpickle file together with a metadata dict containing the tool `__version__` and a timestamp ([session_manager.py L93-L100](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/session_manager.py#L93-L100)); on load, a version mismatch is warned about ([L126-L135](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/session_manager.py#L126-L135)). The saved session state includes `SAVED_ANALYSES` ([state_keys.py L21](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/state_keys.py#L13-L21)), and each saved analysis stores its result, method and parameters ([analysis_helper.py L237-L252](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis_helper.py#L237-L252)); the Results page displays the stored parameters ([07_Results.py L30-L38](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/pages_/07_Results.py#L30-L38)), and analyses can be downloaded as an "analysis info" CSV of parameters ([analysis_helper.py L215-L234](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis_helper.py#L215-L234)).

What is not recorded: random seeds. Randomness exists in the pipeline — kNN/random-forest imputation and quantile normalisation use fixed `random_state=0` ([preprocessing.py L218, L268](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L218-L268)) and the multicova module takes a `seed` argument defaulting to 42 ([multicova.py L58, L648](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/multicova/multicova.py#L58-L58)) — but no code path I found writes any seed into the saved session, the saved analyses or a downloaded result. Since the criterion requires version, parameters *and* random seeds to be recorded, and only the first two are, this is ✗.

- [session_manager.py — save metadata with version and timestamp](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/session_manager.py#L93-L100)
- [analysis_helper.py — saved analysis stores parameters](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis_helper.py#L237-L252)
- [07_Results.py — parameters shown with each saved analysis](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/pages_/07_Results.py#L30-L38)
- [preprocessing.py — fixed internal random_state values, not recorded as seed](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L218-L218)
- [multicova.py — seed parameter with code default](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/multicova/multicova.py#L648-L648)

## 2. WRK-REP-RERUN: no test or documented procedure for identical reruns

I searched the repository for any test or documentation asserting that rerunning with the same inputs and parameters yields identical results. The CI workflow runs the pytest suite and executes the notebooks with `pytest --nbmake` ([build_and_test.yml L52-L62](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/.github/workflows/build_and_test.yml#L52-L62)), but the notebook tests only fail when a cell raises; they do not compare outputs across reruns. The pytest suite (`tests/`) contains unit tests for loaders, the dataset, GUI pages, the volcano plot and the DEA framework, none of which asserts rerun identity. The documentation (README, `docs/`) contains no reproducibility or determinism procedure.

What exists in the design that favours determinism: internal randomness uses fixed values (`random_state=0` in imputation and quantile normalisation, `seed=42` defaults in multicova, [preprocessing.py L218, L268](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L218-L218); [multicova.py L575-L580](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/multicova/multicova.py#L575-L580)), and session files capture version and parameters (see 1). But the criterion requires identical reruns to be *shown by a test or documented procedure*, and the tool claims the workflow part while providing neither. Verdict ✗.

- [build_and_test.yml — the only test execution commands (pytest, nbmake); no rerun-identity check](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/.github/workflows/build_and_test.yml#L52-L62)
- [multicova.py — fixed default seed exists in code but is not tied to any reproducibility test](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/multicova/multicova.py#L575-L580)

## 3. WRK-STD-EXTTEST: end-to-end tests on example data exist, but the cited standards are not met

The criterion statement is met in substance: `nbs/liu_2019.ipynb` runs the full workflow on the bundled example data — load `testfiles/maxquant/proteinGroups.txt` with `MaxQuantLoader` and build a `DataSet` ([L84-L97](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/nbs/liu_2019.ipynb#L84-L97)), preprocess with quantile normalisation and kNN imputation ([L137-L145](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/nbs/liu_2019.ipynb#L137-L145)), and run a two-group differential-expression volcano analysis ([L217-L226](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/nbs/liu_2019.ipynb#L217-L226)) — and CI executes these notebooks as tests via `pytest --nbmake` ([build_and_test.yml L57-L62](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/.github/workflows/build_and_test.yml#L57-L62)). GUI page tests also exercise import, overview and preprocessing pages against `testfiles` ([conftest.py L44-L55](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/gui/conftest.py#L44-L55), [test_04_preprocessing.py L34-L48](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/gui/test_04_preprocessing.py#L34-L48)).

The cited standards, however, are not met. G5.10 asks that extended tests be run under a common framework *but be switched on by flags*; here the notebooks run unconditionally in every CI job, and one notebook (`ramus_2016.ipynb`) is excluded by a hardcoded `grep -v` with only a `# TODO add the excluded notebook` comment and no documented reason ([build_and_test.yml L59-L62](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/.github/workflows/build_and_test.yml#L59-L62)). G5.12 asks that conditions necessary to run extended tests be described in developer documentation such as a `CONTRIBUTING.md` or `tests/README.md`; the repository contains neither (a `find` for `*contribut*`, `*test*readme*`, `DEVELOP*` returns nothing), and neither the README's contribution section nor `docs/` mentions the test setup. Since the cited codes are not met, the verdict is ✗ even though the statement itself is covered.

- [build_and_test.yml — notebook tests run unconditionally; one notebook excluded without documented reason](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/.github/workflows/build_and_test.yml#L52-L62)
- [liu_2019.ipynb — end-to-end workflow on bundled example data](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/nbs/liu_2019.ipynb#L84-L97)
- [conftest.py — GUI test dataset built from bundled testfiles](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/gui/conftest.py#L44-L55)

# Defects noticed

- none

# Not run

- The tool, its tests, its CI workflows and its notebooks were never executed (read-only review); CI behaviour of the notebook tests is read from `.github/workflows/build_and_test.yml`, not observed.
- `docs/workflow_mq.html` (the embedded rendered workflow example referenced by `docs/workflow_example.rst`) was not inspected in detail; it is a static HTML export.
- Runtime behaviour of saving/loading a session in the Streamlit app (that a loaded session truly restores the app at any workflow step) was not verified by execution; the "re-entry or restart from any step" verdict rests on reading `session_manager.py` and the Home page code.
- Whether the published Docker image `mannlabs/alphastats` corresponds to the Dockerfile at this commit could not be checked (no network access beyond cloning the repository).
- The search for a configuration-file-driven non-interactive run covered README, `docs/`, `pyproject.toml` and a repository-wide grep, but arbitrary undocumented entry points could exist; the CLI entry point (`alphastats` script → `alphastats.gui.gui:run`, [pyproject.toml L50-L51](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/pyproject.toml#L50-L51)) only launches the GUI.