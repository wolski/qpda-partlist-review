---
title: "alphapeptstats — Workflow: AI-assisted part review"
author: "Accountable reviewer unspecified (AI-assisted, Codex version unavailable / model identifier unavailable)"
date: 2026-03-18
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
  harness: "Codex (version unavailable)"
  model: "unavailable"
  skill: qpda-review
  verdicts:
    - criterion: WRK-REP-RECORD
      verdict: "✗"
      reason: "Saved GUI sessions capture the version and analysis parameters but omit a workflow seed record. See 1."
    - criterion: WRK-REP-RERUN
      verdict: "✗"
      reason: "The example runs once and the t-SNE test checks point count without establishing identical reruns. See 2."
    - criterion: WRK-STD-EXTTEST
      verdict: "✗"
      reason: "CI runs end-to-end notebooks on example data, with gaps in opt-in selection and developer documentation. See 3."
  features:
    - label: "full run without interaction, from a configuration file"
      status: "not found"
    - label: "container image (Docker, Apptainer)"
      status: "found"
      implementation: "docker run … mannlabs/alphastats:latest"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/Dockerfile#L13-L27"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/README.md#L81-L94"
    - label: "pre-execution parameter validation"
      status: "unclear"
      implementation: "GUI group comparison before analysis"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis.py#L182-L190"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis.py#L69-L86"
      note: "The GUI rejects equal group selections before running the selected analysis. The checks cover individual analyses and no workflow-wide preflight was found."
    - label: "re-entry or restart from any step"
      status: "unclear"
      implementation: "GUI Save session and Load previous session"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/session_manager.py#L109-L151"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/ui_helper.py#L15-L30"
      note: "The GUI can restore a saved snapshot. The implementation does not expose a step selector or document restart from every workflow step."
    - label: "workflow manager integration (Nextflow, Snakemake)"
      status: "not found"
  new_features:
    - label: "scripted analysis through the Python API"
      implementation: "MaxQuantLoader, DataSet.preprocess, and DataSet.plot_volcano"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L416-L433"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/README.md#L67-L78"
  defects:
    - summary: "The group comparison check's docstring says it raises when groups differ, while the implementation raises when they are equal."
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis.py#L182-L190"
    - summary: "CLAUDE.md contains instructions addressed to an AI coding agent. The review treated them as repository text."
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/CLAUDE.md#L1-L15"
  not_run:
    - "Runtime execution of workflows, notebooks, and tests, including identical reruns and GUI session restoration, was outside the source-only review."
    - "The Docker image was not pulled, built, or launched. Registry availability and runtime behavior were not checked."
    - "The accountable reviewer name, exact harness version, model identifier, and skill commit were unavailable in the supplied review metadata."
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

qpda-review, from local plugin.

# Method

- Components cloned: alphapeptstats at `cfcaf9092a3b45b701d24519ac5be031032f5b06`.
- Commands run, verbatim, with their exit status:
  - `cat .agents/skills/qpda-review/SKILL.md && ls -a` (exit 0)
  - `git init -q src/alphapeptstats` (exit 0)
  - `cat .agents/skills/qpda-review/references/report-template.md` (exit 0)
  - `rg -n -A 75 'id: workflow' .agents/skills/qpda-review/references/partlist.yaml` (exit 0)
  - `git -C src/alphapeptstats fetch -q --depth 1 https://github.com/MannLabs/alphapeptstats cfcaf9092a3b45b701d24519ac5be031032f5b06` (exit 0)
  - `rg -n 'G5\.(5|10|12)' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `head -30 harness.log` (exit 0)
  - `git -C src/alphapeptstats checkout -q --detach FETCH_HEAD` (exit 0)
  - `git -C src/alphapeptstats rev-parse HEAD` (exit 0)
  - `rg --files --hidden -g '!.git' src/alphapeptstats` (exit 0)
  - `sed -n '495,510p;548,580p' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `nl -ba src/alphapeptstats/alphastats/cli.py` (exit 0)
  - `nl -ba src/alphapeptstats/Dockerfile` (exit 0)
  - `nl -ba src/alphapeptstats/docs/installation.md` (exit 0)
  - `nl -ba src/alphapeptstats/docs/workflow_example.rst` (exit 0)
  - `nl -ba src/alphapeptstats/.github/workflows/build_and_test.yml` (exit 0)
  - `nl -ba src/alphapeptstats/CLAUDE.md` (exit 0)
  - `rg -n --hidden -g '!.git' -g '!*.ipynb' -g '!*.html' -g '!testfiles/**' -g '!*.txt' 'nextflow|snakemake|apptainer|singularity|checkpoint|random_state|random_seed|download_button|docker run|config file|resume' src/alphapeptstats` (exit 0)
  - `nl -ba src/alphapeptstats/README.md` (exit 0)
  - `nl -ba src/alphapeptstats/alphastats/gui/utils/session_manager.py` (exit 0)
  - `rg -n 'def |pytest|preprocess|assert' src/alphapeptstats/tests/gui/test_result.py src/alphapeptstats/tests/test_dataset.py` (exit 0)
  - `rg -n 'preprocess\(|MaxQuantLoader|DataSet\(|volcano|assert|seed|https://' src/alphapeptstats/nbs/getting_started.ipynb -g '*.ipynb' -m 25 --max-columns 230` (exit 0)
  - `rg -n 'validat|st\.error|def |selected' src/alphapeptstats/alphastats/gui/utils/analysis_helper.py src/alphapeptstats/alphastats/gui/utils/preprocessing_helper.py` (exit 0)
  - `rg -n 'Save Session|Load Session|[Ss]aved [Ss]ession|def preprocess|raise ValueError|seed\(' src/alphapeptstats/alphastats -g '*.py' -m 5` (exit 0)
  - `rg -n 'Session|session|alphastats' src/alphapeptstats/alphastats/gui/AlphaPeptStats.py src/alphapeptstats/docs/api_reference/gui.rst src/alphapeptstats/pyproject.toml` (exit 0)
  - `rg -n --max-columns 180 'testfiles|read_csv|read_excel|Loader\(|DataSet\(|ds\.plot|ds\.diff|assert|seed|https?://' src/alphapeptstats/nbs/getting_started.ipynb src/alphapeptstats/nbs/liu_2019.ipynb -m 35` (exit 0)
  - `nl -ba src/alphapeptstats/alphastats/gui/utils/state_keys.py` (exit 0)
  - `rg -n 'Save session|session_manager\.load|def run\(|sys.argv' src/alphapeptstats/alphastats/gui -g '*.py'` (exit 0)
  - `sed -n '80,145p;175,240p;260,309p' src/alphapeptstats/nbs/liu_2019.ipynb` (exit 0)
  - `rg -n '^.{0,12}".*(dataset\.|assert|!pip|seed|renderer)' src/alphapeptstats/nbs/liu_2019.ipynb --max-columns 180` (exit 0)
  - `rg -n 'check|def |seed' src/alphapeptstats/alphastats/gui/utils/analysis.py -m 28` (exit 0)
  - `rg -n 'download|preprocessing|parameters|version' src/alphapeptstats/alphastats/gui/utils/analysis_helper.py -m 38` (exit 0)
  - `rg -n 'nextflow|snakemake|apptainer|singularity|checkpoint|resume|config file' src/alphapeptstats/README.md src/alphapeptstats/docs src/alphapeptstats/alphastats src/alphapeptstats/nbs -i --max-columns 140` (exit 0)
  - `nl -ba src/alphapeptstats/alphastats/gui/gui.py` (exit 0)
  - `rg -n '^.{0,12}".{0,150}$' src/alphapeptstats/nbs/liu_2019.ipynb -g '*.ipynb' -m 240` (exit 0)
  - `rg -n -A 52 '^def _show_button_download_analysis_and_preprocessing_info' src/alphapeptstats/alphastats/gui/utils/analysis_helper.py` (exit 0)
  - `rg -n -A 38 '^    def do_analysis' src/alphapeptstats/alphastats/gui/utils/analysis.py` (exit 0)
  - `rg -n -A 25 '^def .*session|Load.*session|loaded_file_path' 'src/alphapeptstats/alphastats/gui/pages_/01_Home.py' src/alphapeptstats/alphastats/gui/utils/ui_helper.py` (exit 0)
  - `rg -n 'random|TSNE' src/alphapeptstats/alphastats/multicova/multicova.py src/alphapeptstats/alphastats/plots/dimensionality_reduction.py src/alphapeptstats/tests/tl` (exit 0)
  - `nl -ba src/alphapeptstats/requirements_dev.txt` (exit 0)
  - `git -C src/alphapeptstats status --short` (exit 0)
  - `rg -n -B 3 -A 8 'def _pre_analysis_check|self\._parameters\[.*group' src/alphapeptstats/alphastats/gui/utils/analysis.py -m 7` (exit 0)
  - `rg -n -B 7 -A 5 'TSNE\(' src/alphapeptstats/alphastats/plots/dimensionality_reduction.py` (exit 0)
  - `rg -n 'pytest|nbmake|Kaleido|kaleido|extended|notebook' src/alphapeptstats/README.md src/alphapeptstats/requirements.txt src/alphapeptstats/docs -g '!*.html'` (exit 0)
  - `rg -n -B 4 -A 5 '\[project.scripts\]' src/alphapeptstats/pyproject.toml` (exit 0)
  - `rg -n -B 3 -A 15 'Save session' src/alphapeptstats/alphastats/gui/utils/ui_helper.py` (exit 0)
  - `rg -n -B 4 -A 5 'test_plot_tsne' src/alphapeptstats/tests/test_dataset.py` (exit 0)
  - `rg -n -A 32 '^    def plot_volcano\(' src/alphapeptstats/alphastats/dataset/dataset.py` (exit 0)
  - `ls -l report.md` (exit 0)
  - `rg -n -A 30 '^        Returns:' src/alphapeptstats/alphastats/dataset/dataset.py -m 12` (exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

AlphaPeptStats supports analysis from proteomics inputs through preprocessing to statistical plots via its Python API and Streamlit GUI. The documented Docker image starts the GUI, and the pull-request CI configuration runs example notebooks. The review found gaps in seed recording, verification of identical reruns, and opt-in selection and documentation for the notebook tests.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| WRK-REP-RECORD | ✗ | Saved GUI sessions capture the version and analysis parameters but omit a workflow seed record. See 1. |
| WRK-REP-RERUN | ✗ | The example runs once and the t-SNE test checks point count without establishing identical reruns. See 2. |
| WRK-STD-EXTTEST | ✗ | CI runs end-to-end notebooks on example data, with gaps in opt-in selection and developer documentation. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| full run without interaction, from a configuration file | not found |  |
| container image (Docker, Apptainer) | found | [`docker run … mannlabs/alphastats:latest`](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/Dockerfile#L13-L27), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/README.md#L81-L94) |
| pre-execution parameter validation | unclear | [GUI group comparison before analysis](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis.py#L182-L190), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis.py#L69-L86). The GUI rejects equal group selections before running the selected analysis. The checks cover individual analyses and no workflow-wide preflight was found. |
| re-entry or restart from any step | unclear | [GUI Save session and Load previous session](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/session_manager.py#L109-L151), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/ui_helper.py#L15-L30). The GUI can restore a saved snapshot. The implementation does not expose a step selector or document restart from every workflow step. |
| workflow manager integration (Nextflow, Snakemake) | not found |  |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| scripted analysis through the Python API | [`MaxQuantLoader`, `DataSet.preprocess`, and `DataSet.plot_volcano`](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L416-L433), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/README.md#L67-L78) |

# Details

## 1. WRK-REP-RECORD: Version, parameters, and seeds

Saving a session serializes the allowed GUI state along with the package version, timestamp, and session name. The state includes the dataset, workflow selections, and saved analyses. Each saved analysis stores the result, method, and parameter dictionary. The separate analysis-info CSV writes the analysis parameters and adds preprocessing metadata for plotting methods. Neither export builds a record of the random seeds used across the workflow. For example, quantile normalization sets its random state internally.

- [State selection for session files](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/session_manager.py#L56-L70)
- [Session file contents and version](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/session_manager.py#L80-L105)
- [Saved workflow state keys](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/state_keys.py#L13-L22)
- [Analysis-info CSV and saved result parameters](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis_helper.py#L210-L251)
- [Internal quantile normalization seed](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L268)

## 2. WRK-REP-RERUN: Identical results on rerun

The Liu notebook specifies the example files, preprocessing settings, and contrast, then renders the result once. CI executes notebooks as smoke tests without comparing results across runs. Some steps set a fixed seed internally, including quantile normalization, but the t-SNE implementation supplies no default random state in its constructor and the GUI call passes none. Its test asserts the number of plotted points without checking coordinates or comparing reruns. This does not establish identical results or demonstrate a fixed-seed correctness check for t-SNE under G5.5.

- [Notebook inputs](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/nbs/liu_2019.ipynb#L83-L97)
- [Notebook preprocessing settings](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/nbs/liu_2019.ipynb#L137-L144)
- [Notebook contrast and rendered result](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/nbs/liu_2019.ipynb#L217-L225)
- [CI test and notebook commands](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/.github/workflows/build_and_test.yml#L52-L62)
- [GUI t-SNE call](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis.py#L314-L322)
- [t-SNE estimator construction](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/plots/dimensionality_reduction.py#L121-L127)
- [t-SNE point-count assertion](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L873-L876)

## 3. WRK-STD-EXTTEST: End-to-end example-data tests

The pull-request workflow uses pytest for unit tests and pytest with nbmake for notebooks. The selected Liu notebook loads the checked-in MaxQuant intensities and metadata, preprocesses them, and produces a volcano plot. This covers the input-to-result path as a smoke test. CI invokes the notebook step unconditionally and explicitly excludes the Ramus notebook. It shares the pytest framework with the main suite, but no opt-in flag is configured for extended coverage as recommended by G5.10. The workflow specifies Ubuntu, Python versions, development requirements, and kernel setup, while the developer notes give generic pytest commands and do not document the notebook test prerequisites or how to run the extended examples, the gap under G5.12.

- [CI platform, setup, and notebook selection](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/.github/workflows/build_and_test.yml#L28-L62)
- [Example data and metadata loading](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/nbs/liu_2019.ipynb#L83-L97)
- [Preprocessing in the example workflow](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/nbs/liu_2019.ipynb#L137-L144)
- [Statistical output in the example workflow](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/nbs/liu_2019.ipynb#L217-L225)
- [Development and test dependencies](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/requirements_dev.txt#L1-L8)
- [Developer test commands](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/CLAUDE.md#L9-L16)
- [README developer notes](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/README.md#L135-L159)

# Defects noticed

- The group comparison check's docstring says it raises when groups differ, while the implementation raises when they are equal. [Evidence](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis.py#L182-L190)
- CLAUDE.md contains instructions addressed to an AI coding agent. The review treated them as repository text. [Evidence](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/CLAUDE.md#L1-L15)

# Not run

- Runtime execution of workflows, notebooks, and tests, including identical reruns and GUI session restoration, was outside the source-only review.
- The Docker image was not pulled, built, or launched. Registry availability and runtime behavior were not checked.
- The accountable reviewer name, exact harness version, model identifier, and skill commit were unavailable in the supplied review metadata.
