---
title: "alphapepttools — UI: AI-assisted part review"
author: "unattended qpda run operator (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: alphapepttools
  part: ui
  components:
    - name: alphapepttools
      repository: https://github.com/MannLabs/alphapepttools
      version: v0.5.1
      commit: a72c02b051954b2bc63b8b3abf89d58c2fad7445
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: UI-REP-EXPORT
      verdict: "not claimed"
      reason: "The tool offers no graphical or web interface at all, so there are no interface settings to record. See 1."
  features:
    - label: "graphical configuration"
      status: "not found"
    - label: "web application"
      status: "not found"
    - label: "interactive result exploration"
      status: "not found"
  new_features: []
  defects: []
  not_run:
    - "The tool was not installed or executed; no notebook or tutorial was run, only read as source."
    - "The rendered documentation website was not checked; only documentation files committed at the tag were inspected."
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

# Skill

qpda-review, from local plugin (no repository URL or commit known).

# Method

- Components cloned: alphapepttools at a72c02b051954b2bc63b8b3abf89d58c2fad7445 (tag v0.5.1)
- Commands run, verbatim, with their exit status:
  - `git clone --depth 1 --branch v0.5.1 https://github.com/MannLabs/alphapepttools src/alphapepttools` — exit 0
  - `git -C src/alphapepttools rev-parse HEAD` — exit 0
  - `ls src/alphapepttools && ls src/alphapepttools/src 2>/dev/null; find src/alphapepttools -maxdepth 2 -type d | head -40` — exit 0
  - `grep -rn -il 'streamlit\|gradio\|shiny\|dash\|flask\|gui\|web app\|webapp' src/alphapepttools --include='*.py' --include='*.md' --include='*.toml' --include='*.rst' --include='*.yml' --include='*.yaml' | head -30` — exit 0
  - `grep -rn -i 'streamlit\|gradio\|shiny\|web app\|webapp\|gui' src/alphapepttools/README.md src/alphapepttools/docs/contributing.md src/alphapepttools/tests/tl/test_diff_exp.py src/alphapepttools/.github/ISSUE_TEMPLATE/bug_report.yml` — exit 0
  - `ls src/alphapepttools/docs src/alphapepttools/src/alphapepttools/tl` — exit 0
  - `grep -rn -i 'ipywidgets\|plotly\|holoviews\|panel\|voila\|bqplot\|altair\|bokeh\|dash\|notebook' src/alphapepttools/pyproject.toml` — exit 0
  - `grep -rn -il 'ipywidgets\|plotly\|holoviews\|altair\|bokeh' src/alphapepttools/src src/alphapepttools/tests src/alphapepttools/docs | head` — exit 0
  - `grep -o -i 'ipywidgets\|plotly\|holoviews\|altair\|bokeh' src/alphapepttools/docs/notebooks/studies/study_02_peptidomics_pelsa.ipynb src/alphapepttools/docs/notebooks/tutorials/tutorial_03_basic_PCA_workflow.ipynb src/alphapepttools/docs/notebooks/tutorials/tutorial_05_tmt-data.ipynb | sort | uniq -c` — exit 0
  - `grep -n 'dependencies' -A 40 src/alphapepttools/pyproject.toml | sed -n '1,60p'` — exit 0
  - `grep -n -B2 -A2 'ipywidgets' src/alphapepttools/docs/notebooks/tutorials/tutorial_03_basic_PCA_workflow.ipynb` — exit 0
  - `grep -rn -i 'interactive\|notebook' src/alphapepttools/docs/tutorials.md src/alphapepttools/docs/api.md | head -20` — exit 0
  - `grep -rn -i 'interactive' src/alphapepttools/docs src/alphapepttools/README.md src/alphapepttools/src | grep -v '.ipynb' | head -20` — exit 1 (no matches)
  - `grep -rn -i 'gui\|graphical\|web app\|browser' src/alphapepttools/docs/*.md | head -20` — exit 0
  - `grep -n -i 'scripts\|entry' src/alphapepttools/pyproject.toml; grep -rn 'argparse\|click\|typer' src/alphapepttools/src/alphapepttools | head` — exit 0
  - `nl -ba` reads of README.md, pyproject.toml, tutorials.md, pl/__init__.py for line-anchored citations — exit 0
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

alphapepttools v0.5.1 is a scverse-native Python library for downstream proteomics analysis, built on AnnData and matplotlib; it explicitly aims to stay "as close to pure python as possible" and offers no graphical interface, web application, or interactive result-exploration UI of its own. Consequently the `ui` part is not offered by this tool: all three feature rows are "not found" and the single criterion, UI-REP-EXPORT, is "not claimed".

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| UI-REP-EXPORT | not claimed | The tool provides no interface, so no interface settings exist to record. See 1. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| graphical configuration | not found | |
| web application | not found | |
| interactive result exploration | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| none | |

# Details

## 1. UI-REP-EXPORT: no interface, so nothing to export

The `ui` part covers interactive, graphical or web use. I searched the whole repository at tag v0.5.1 for any such interface: `README.md` and all Markdown under `docs/` (including `tutorials.md`, `api.md`, `index.md`, `contributing.md`), `pyproject.toml`, the full source tree under `src/alphapepttools/`, the test tree, and the notebook sources under `docs/notebooks/`. Grep for `streamlit`, `gradio`, `shiny`, `dash`, `flask`, `panel`, `voila`, `bokeh`, `plotly`, `altair`, `holoviews`, `bqplot`, `gui`, `graphical`, `web app`, `webapp` and `browser` found no interface code and no interface documentation. The only hits were incidental: `docs/contributing.md` L152 mentions that IDEs provide a GUI to run tests, `.github/ISSUE_TEMPLATE/bug_report.yml` links to a minimal-bug-report guide, and `ipywidgets` appears three times only inside stored tqdm warning output in notebook outputs, never as a dependency or code path. `pyproject.toml` L26–L41 lists the runtime dependencies (alphabase, anndata, bpca, cmcrameri, matplotlib, mudata, mulink, openpyxl, pyarrow, scanpy, scikit-learn, session-info2, tqdm) — none is an interface framework — and the file defines no console-script entry point; grep for `argparse`, `click` and `typer` in the source found nothing either.

The tool's own documented design confirms this: the README (L23–L27) states that "Functionalities are intended to be as close to pure python as possible", that visualization returns plain matplotlib `Axes`/`Figure` instances so the user layers on their own visualization, and that all functions are standalone. The plotting module `pl` (`src/alphapepttools/src/alphapepttools/pl/`) provides static matplotlib plotting functions (`plot_pca`, `volcano`, `scatter`, ...); these are library functions for the user's own scripts and notebooks, not an interactive interface offered by the tool. Since the tool does not offer any graphical or web interface in this part, the criterion UI-REP-EXPORT — which concerns recording interface-chosen settings — is "not claimed".

- [README.md, design statement (L23–L27)](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/README.md#L23-L27)
- [pyproject.toml, runtime dependencies with no interface framework (L26–L41)](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/pyproject.toml#L26-L41)
- [pl/__init__.py, exported plotting functions (L1–L23)](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pl/__init__.py#L1-L23)

# Defects noticed

- none

# Not run

- The tool was not installed or executed; no notebook, tutorial or test was run, only read as source.
- The rendered documentation website (mannlabs.github.io/alphapepttools) was not checked, per the no-network rule beyond cloning; only documentation committed at the tag was inspected.
- Notebook contents were searched by grep for interface keywords rather than read cell by cell; the three `ipywidgets` hits were individually inspected and are stored warning text, but a full manual read of all ~15 notebooks was not performed.