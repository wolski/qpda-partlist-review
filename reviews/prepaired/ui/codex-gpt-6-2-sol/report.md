---
title: "prepaired — UI: AI-assisted part review"
author: "Codex (AI-assisted, Codex CLI, version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: prepaired
  part: ui
  components:
    - name: PrePAIReD
      repository: https://github.com/Ralser-lab/PrePAIReD
      version: 5269d1639d8ce5c39d3073b47224da1f4b5d1df4
      commit: 5269d1639d8ce5c39d3073b47224da1f4b5d1df4
  harness: "Codex CLI (version unavailable)"
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: UI-REP-EXPORT
      verdict: "✓"
      reason: "Successful runs archive the GUI-generated workflow settings with the report, and Nextflow can reuse the restored files from the command line. See 1."
  features:
    - label: graphical configuration
      status: "found"
      implementation: "Initialization/gui.py workflow editor and Generate Files action"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/gui.py#L3288-L3312"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L360-L368"
    - label: web application
      status: "not found"
    - label: interactive result exploration
      status: "not found"
  new_features: []
  defects:
    - summary: "The README links the GUI setup instructions to docs/Manual_alpha_version.pdf, while its documentation badge points to the tracked docs/Manual_PrePAIReD.pdf."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L615-L625"
    - summary: "The README says the alternative parameter generator can create all four files, then says Config_data.txt must be created manually."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L360-L372"
    - summary: "The generated run_info.txt suggests loading the archived settings in the GUI, whose Load configuration action expects workflow JSON. The separate Config.txt picker only populates the rerun-step list."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L321-L330"
  not_run:
    - "GUI launch and interaction, Nextflow execution and replay, and rendering of generated reports were not checked because this was a source-only review. No UI test suite was found in the pinned tree."
    - "The PDF manual and image-version PDF were not inspected because the skill restricts inspection to text commands."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: prepaired
> Part: ui
> Components, each to be cloned at the given version:
> - PrePAIReD: https://github.com/Ralser-lab/PrePAIReD at 5269d1639d8ce5c39d3073b47224da1f4b5d1df4
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from the local plugin.

# Method

- Components cloned: PrePAIReD at `5269d1639d8ce5c39d3073b47224da1f4b5d1df4`.
- Commands run, verbatim, with their exit status

```text
0  cat .agents/skills/qpda-review/SKILL.md; ls -a
0  git init -q src/PrePAIReD
0  cat input/scope.json
0  cat .agents/skills/qpda-review/references/report-template.md
0  rg -n '(^#+.*[Uu]ser interface|`ui`|UI-)' .agents/skills/qpda-review/references/partlist.md
0  git -C src/PrePAIReD fetch -q --depth 1 https://github.com/Ralser-lab/PrePAIReD 5269d1639d8ce5c39d3073b47224da1f4b5d1df4
0  sed -n '232,253p' .agents/skills/qpda-review/references/partlist.md
0  head -40 harness.log
0  git -C src/PrePAIReD checkout -q --detach FETCH_HEAD
0  git -C src/PrePAIReD rev-parse HEAD
0  rg --files src/PrePAIReD
0  ls -a input
0  git -C src/PrePAIReD status --short
0  nl -ba src/PrePAIReD/README.md
0  nl -ba src/PrePAIReD/Initialization/README.md
0  nl -ba src/PrePAIReD/run_pipeline.sh
0  nl -ba src/PrePAIReD/Initialization/Initialize.py
0  rg -n 'gui|parameter|publishDir|report' src/PrePAIReD/nextflow.nf
0  rg -n -i 'shiny|dash|streamlit|flask|plotly|interactiv|QFileDialog|QApplication|save|export' src/PrePAIReD -g '!*.ipynb' -g '!*.pdf'
0  nl -ba src/PrePAIReD/REPRODUCIBILITY.md
0  rg --files --hidden -g '!.git' src/PrePAIReD
0  rg -n -i 'gui|settings files|--config|nextflow run' src/PrePAIReD/README.md
0  rg -n 'open\(|copy|config_data|run_history|Initialize.py|Parameters.txt|snapshot' src/PrePAIReD/nextflow.nf
0  rg -n '^(class |def |    def )|generate_parameters|Config.*txt|nextflow|QWeb|report' src/PrePAIReD/Initialization/gui.py
0  rg -n '^(def |if __name__)|gui|Config.*txt|Parameters.txt' src/PrePAIReD/Initialization/{Initialize,parameter_generation,gui_funcs}.py
0  rg -n -i --max-columns 200 '\b(shiny|streamlit|flask|plotly|bokeh|gradio|fastapi|interactive|ipywidgets|dash|mpld3)\b' src/PrePAIReD -g '!*.pdf'
0  rg -n '^def |\.png|\.pdf' src/PrePAIReD/modules_python/report.py
0  nl -ba src/PrePAIReD/example/README.md
0  grep -n -A 13 -B 8 'All files are automatically generated\|python gui.py\|After a successful run\|Step folders contain' src/PrePAIReD/README.md
0  grep -n -A 35 'def generate_files\|def save_configuration\|if __name__' src/PrePAIReD/Initialization/gui.py
0  grep -n -A 60 'def write_output' src/PrePAIReD/Initialization/gui_funcs.py
0  grep -n -A 39 -B 3 'def config_data =\|def historyInputs\|def saveRunHistory\|def historySettings\|saveRunHistory(' src/PrePAIReD/nextflow.nf
0  grep -n -A 35 -B 4 "'Parameters.txt'        : new File(WORKDIR_ABS" src/PrePAIReD/nextflow.nf
0  grep -n -A 30 -B 12 'chunk = Path' src/PrePAIReD/modules_python/report.py
1  rg -n -i --max-columns 180 'matplotlib|%matplotlib|plt.show|display\(|widgets|plotly' src/PrePAIReD/example/Example_normalisation.ipynb
0  rg --files --hidden -g '!.git' src/PrePAIReD -g '*test*' -g '*spec*'
0  git -C src/PrePAIReD ls-files
0  grep -n -A 33 -B 6 'Generate files\|Generate Files\|def get_configuration_dict' src/PrePAIReD/Initialization/gui.py
1  grep -n -A 96 'def captureSettings' src/PrePAIReD/nextflow.nf
0  grep -n -A 18 -B 10 'Run failed: nothing saved' src/PrePAIReD/nextflow.nf
0  grep -n -A 13 -B 5 'evalConfig =\|Channel.value\|file("${projectDir}/Initialization/Initialize.py")' src/PrePAIReD/nextflow.nf
0  grep -n -A 15 -B 4 'nextflow_report.html\|nextflow_timeline.html' src/PrePAIReD/nextflow.config
0  grep -n -A 12 -B 4 'write_output\|setStyleSheet' src/PrePAIReD/Initialization/gui.py
0  grep -n -A 72 'captureSettings(Map\|writeRunHistory(' src/PrePAIReD/nextflow.nf
0  grep -n -A 17 'workflow.onComplete\|saveHistory\|writeHistory' src/PrePAIReD/nextflow.nf
0  grep -n -A 27 'def build_param_row' src/PrePAIReD/Initialization/gui.py
0  grep -n -A 10 -B 2 'config_file_path = os.path.join(outpath' src/PrePAIReD/Initialization/parameter_generation.py
0  git -C src/PrePAIReD status --porcelain
0  grep -n -A 29 -B 3 'def load_config_file' src/PrePAIReD/Initialization/gui.py
0  grep -n -A 23 -B 4 'def write_config_data' src/PrePAIReD/Initialization/gui_funcs.py
1  rg -n -i --max-columns 200 'def test_|unittest|testthat|pytest|@Test' src/PrePAIReD -g '*.py' -g '*.R' -g '*.nf'
0  grep -n -A 13 -B 3 'nextflow run "/PATH/TO/PrePAIReD/nextflow.nf"' src/PrePAIReD/README.md
```

- Nothing of the tool was installed or executed. I read the documentation and source and checked the tracked tree for UI tests. All evidence is source-traced.
- No files in the cloned repository were modified.

# Headline

PrePAIReD provides a desktop workflow editor for configuring proteomics preprocessing. Nextflow records the exported settings with successful runs and can replay them from the command line. The documented analysis outputs are tables, figures, and a PDF report.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| UI-REP-EXPORT | ✓ | Successful runs archive the GUI-generated workflow settings with the report, and Nextflow can reuse the restored files from the command line. See 1. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| graphical configuration | found | [Initialization/gui.py workflow editor and Generate Files action](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/gui.py#L3288-L3312), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L360-L368) |
| web application | not found | |
| interactive result exploration | not found | |

New features (no row yet):

none

# Details

## 1. UI-REP-EXPORT: Settings recorded and replayable

The desktop GUI builds controls for analysis parameters and collects the ordered steps and their settings. **Generate Files** writes the four text settings files used by Nextflow. At startup, Nextflow reads those files and captures copies. On success it writes the copies to `run_history/` alongside the available final PDF and records the command line and input checksums. The README documents restoring the settings and inputs and repeating the run with the recorded command, code, and image. This satisfies both parts of the criterion for successful runs. The history is best effort and the replay uses separately retained input files or seed outputs.

- [Desktop parameter controls](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/gui.py#L314-L339)
- [Ordered workflow settings](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/gui.py#L3361-L3385)
- [GUI export handler](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/gui.py#L3459-L3481)
- [Settings file writers](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/gui_funcs.py#L862-L870)
- [Nextflow configuration loading](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1436-L1466)
- [Startup capture, checksums, and command line](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1784-L1817)
- [Archive writer and restore instructions](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L299-L335)
- [Successful-run archive and report](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1933-L1953)
- [Documented command-line launch](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L508-L516)
- [Run history and replay documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L695-L701)

The source exposes a PySide desktop window. The workflow generates PDF analysis reports and Nextflow's HTML execution report and timeline. The example notebook documents manual module use. I found no browser-based analysis entry point or interface for interactive inspection of the analysis outputs.

- [Desktop application entry point](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/gui.py#L3630-L3642)
- [Analysis PDF output](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/report.py#L854-L879)
- [Nextflow execution reports](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.config#L174-L189)
- [Example notebook description](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/example/README.md#L1-L1)

# Defects noticed

- The README links the GUI setup instructions to docs/Manual_alpha_version.pdf, while its documentation badge points to the tracked docs/Manual_PrePAIReD.pdf. [GUI setup link](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L615-L625), [documentation badge](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L1-L9).
- The README says the alternative parameter generator can create all four files, then says Config_data.txt must be created manually. [Settings-generation instructions](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L360-L372).
- The generated run_info.txt suggests loading the archived settings in the GUI, whose Load configuration action expects workflow JSON. The separate Config.txt picker only populates the rerun-step list. [Generated restore instructions](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L321-L330), [JSON loader](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/gui.py#L3407-L3422), [rerun-step picker](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/gui.py#L3253-L3263).

# Not run

- GUI launch and interaction, Nextflow execution and replay, and rendering of generated reports were not checked because this was a source-only review. No UI test suite was found in the pinned tree.
- The PDF manual and image-version PDF were not inspected because the skill restricts inspection to text commands.
