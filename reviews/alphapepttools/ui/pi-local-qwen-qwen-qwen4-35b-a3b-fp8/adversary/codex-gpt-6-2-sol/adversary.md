---
title: "alphapepttools — UI: adversary review"
author: "unattended qpda run operator (AI-assisted, Codex version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: alphapepttools
  part: ui
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: Codex version unavailable
  model: GPT-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: UI-REP-EXPORT
      outcome: "confirmed"
      reason: "The pinned source documents Python plotting and notebook workflows and shows no analysis settings chosen through an interface. See 1."
  feature_checks: []
  not_run:
    - "Package installation, execution, tests, notebooks, and documentation builds were excluded by the skill."
    - "The hosted documentation and runtime behavior of external plotting backends were outside the pinned-source check."
    - "The active Codex harness version and more specific model identifier were unavailable in the session metadata."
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
- Session read: `input/session.jsonl`. Line numbers below identify tool-call records. The reviewer opened the qpda-review skill, its part list and report template, and the repository README using the read tool. The shell returned excerpts from `docs/index.md`, `docs/tutorials.md`, `docs/contributing.md`, `tests/tl/test_diff_exp.py`, `.github/ISSUE_TEMPLATE/bug_report.yml`, `pyproject.toml`, `pl/plots.py`, `pl/__init__.py` and the PCA tutorial notebook. The session recorded a write to `report.md`. Shell calls in order:
  - Line 11, `git clone --depth 1 --branch v0.5.1 https://github.com/MannLabs/alphapepttools src/alphapepttools 2>&1; echo "exit: $?"`
  - Line 11, `env | grep -i '^PI_' | head -20`
  - Line 14, `git -C src/alphapepttools rev-parse HEAD`
  - Line 14, `ls src/alphapepttools && ls src/alphapepttools/src 2>/dev/null; find src/alphapepttools -maxdepth 2 -type d | head -40`
  - Line 17, `ls src/alphapepttools/src/alphapepttools; ls src/alphapepttools/src/alphapepttools/pl 2>/dev/null`
  - Line 17, `grep -rn -il 'streamlit\|gradio\|shiny\|dash\|flask\|gui\|web app\|webapp' src/alphapepttools --include='*.py' --include='*.md' --include='*.toml' --include='*.rst' --include='*.yml' --include='*.yaml' | head -30`
  - Line 20, `grep -rn -i 'streamlit\|gradio\|shiny\|web app\|webapp\|gui' src/alphapepttools/README.md src/alphapepttools/docs/contributing.md src/alphapepttools/tests/tl/test_diff_exp.py src/alphapepttools/.github/ISSUE_TEMPLATE/bug_report.yml`
  - Line 20, `ls src/alphapepttools/docs src/alphapepttools/src/alphapepttools/tl`
  - Line 23, `ls src/alphapepttools/docs/notebooks; head -50 src/alphapepttools/docs/index.md`
  - Line 26, `grep -rn -i 'ipywidgets\|plotly\|holoviews\|panel\|voila\|bqplot\|altair\|bokeh\|dash\|notebook' src/alphapepttools/pyproject.toml`
  - Line 26, `grep -rn -il 'ipywidgets\|plotly\|holoviews\|altair\|bokeh' src/alphapepttools/src src/alphapepttools/tests src/alphapepttools/docs | head`
  - Line 29, `sed -n '220,260p' src/alphapepttools/pyproject.toml`
  - Line 29, `grep -n -i 'plotly' src/alphapepttools/docs/notebooks/tutorials/tutorial_03_basic_PCA_workflow.ipynb | head; grep -rn 'plotly' src/alphapepttools/src/alphapepttools | head`
  - Line 32, `grep -o -i 'ipywidgets\|plotly\|holoviews\|altair\|bokeh' src/alphapepttools/docs/notebooks/studies/study_02_peptidomics_pelsa.ipynb src/alphapepttools/docs/notebooks/tutorials/tutorial_03_basic_PCA_workflow.ipynb src/alphapepttools/docs/notebooks/tutorials/tutorial_05_tmt-data.ipynb | sort | uniq -c`
  - Line 32, `grep -n 'dependencies' -A 40 src/alphapepttools/pyproject.toml | sed -n '1,60p'`
  - Line 35, `grep -n -B2 -A2 'ipywidgets' src/alphapepttools/docs/notebooks/tutorials/tutorial_03_basic_PCA_workflow.ipynb`
  - Line 35, `grep -rn -i 'interactive\|notebook' src/alphapepttools/docs/tutorials.md src/alphapepttools/docs/api.md | head -20`
  - Line 38, `grep -rn -i 'interactive' src/alphapepttools/docs src/alphapepttools/README.md src/alphapepttools/src | grep -v '.ipynb' | head -20`
  - Line 38, `grep -rn -i 'gui\|graphical\|web app\|browser' src/alphapepttools/docs/*.md | head -20`
  - Line 41, `grep -n -i 'scripts\|entry' src/alphapepttools/pyproject.toml; grep -rn 'argparse\|click\|typer' src/alphapepttools/src/alphapepttools | head`
  - Line 41, `nl -ba src/alphapepttools/pyproject.toml | sed -n '1,25p'`
  - Line 44, `grep -m1 '"version"' <home>/.local/share/fnm/node-versions/v24.11.1/installation/lib/node_modules/@earendil-works/pi-coding-agent/package.json`
  - Line 44, `grep -rn -i 'notebook\|jupyter' src/alphapepttools/docs/tutorials.md | head; nl -ba src/alphapepttools/docs/tutorials.md | sed -n '1,40p'`
  - Line 47, `nl -ba src/alphapepttools/README.md | sed -n '17,36p'`
  - Line 47, `grep -rn 'def plot' src/alphapepttools/src/alphapepttools/pl/plots.py | head; nl -ba src/alphapepttools/src/alphapepttools/pl/__init__.py | head -30`
  - Line 52, `python3 -c "\nimport yaml, re\nt = open('report.md').read()\nm = re.match(r'^---\n(.*?)\n---\n', t, re.S)\nd = yaml.safe_load(m.group(1))\nq = d['qpda']\nprint('verdicts:', [(v['criterion'], v['verdict']) for v in q['verdicts']])\nprint('features:', [(f['label'], f['status']) for f in q['features']])\nprint('commit:', q['components'][0]['commit'])\nprint('YAML OK')\n"`
  - Line 54, `ruby -ryaml -e 't=File.read("report.md"); m=t[/\A---\n(.*?)\n---\n/m,1]; d=YAML.safe_load(m); q=d["qpda"]; puts q["verdicts"].map{|v| [v["criterion"],v["verdict"]]}.inspect; puts q["features"].map{|f| [f["label"],f["status"]]}.inspect; puts q["components"][0]["commit"]; puts "YAML OK"'`
  - Line 56, `ruby -ryaml -e 't=File.read("report.md"); m=t[/\A---\n(.*?)\n---\n/m,1]; d=YAML.safe_load(m, permitted_classes:[Date]); q=d["qpda"]; puts q["verdicts"].map{|v| [v["criterion"],v["verdict"]]}.inspect; puts q["features"].map{|f| [f["label"],f["status"]]}.inspect; puts q["components"][0]["commit"]; puts "YAML OK"'`
  - Line 58, `ruby -ryaml -rdate -e 't=File.read("report.md"); m=t[/\A---\n(.*?)\n---\n/m,1]; d=YAML.safe_load(m, permitted_classes:[Date]); q=d["qpda"]; puts q["verdicts"].map{|v| [v["criterion"],v["verdict"]]}.inspect; puts q["features"].map{|f| [f["label"],f["status"]]}.inspect; puts q["components"][0]["commit"]; puts "YAML OK"'`
- Prompt check: “passed: the session's first user message equals the rendered prompt”

# Headline

One verdict confirmed, zero disputed, and zero false feature claims across zero eligible feature entries. The session shows source inspection and report validation, with no installation or execution of alphapepttools.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| UI-REP-EXPORT | not claimed | confirmed | The pinned source documents Python plotting and notebook workflows and shows no analysis settings chosen through an interface. See 1. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |

# Details

## 1. UI-REP-EXPORT: The documented workflow uses Python

The UI part asks whether settings chosen in an interactive graphical or web interface are recorded with the results and can be reused outside that interface. The criterion has no associated standard. The cited README lines describe standalone statistical and preprocessing functions and Matplotlib objects for visualization. The cited dependency range and plotting exports match the report. The tutorial index lists notebook workflows and the public `save_figure` function writes a Matplotlib figure using arguments passed from Python. Searches of the pinned documentation, notebooks, package and tests for app entry points, widget code and plotting event handlers produced no tool-provided controls for choosing or exporting analysis settings. Matplotlib display functions can expose backend navigation controls for figures. The documented analysis settings are supplied in Python.

The session returned all three linked ranges. It showed the dependency range via numbered grep output at lines 32–34 of the session, while the separate `nl -ba` call returned only TOML lines 1–25. The review also says it individually inspected the widget warnings in three notebooks. The session shows counts for all three and surrounding warning text only for the PCA tutorial. Independent source inspection found one stored tqdm warning line in each notebook, with two mentions of `ipywidgets` on each line. The session shows separate keyword searches with different scopes. In particular, several framework names were searched only in `pyproject.toml` and the browser search was limited to documentation Markdown. The report's claimed exit status of 1 for the no-match interactive search is unsupported by the session, which shows a successful tool result with no output. These discrepancies concern the reported inspection method. The cited design evidence and independent search support the verdict.

- [README design statement](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/README.md#L23-L27)
- [Runtime dependencies](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/pyproject.toml#L26-L41)
- [Plotting exports](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pl/__init__.py#L1-L23)
- [Notebook tutorial index](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/tutorials.md#L20-L35)
- [Figure export signature and documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pl/figure.py#L673-L701)
- [Figure export implementation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pl/figure.py#L740-L752)

# Not run

- Package installation, execution, tests, notebooks, and documentation builds were excluded by the skill.
- The hosted documentation and runtime behavior of external plotting backends were outside the pinned-source check.
- The active Codex harness version and more specific model identifier were unavailable in the session metadata.
