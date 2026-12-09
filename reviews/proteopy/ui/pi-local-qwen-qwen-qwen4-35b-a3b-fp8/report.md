---
title: "proteopy — UI: AI-assisted part review"
author: "QPDA review operator (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: proteopy
  part: ui
  components:
    - name: proteopy
      repository: https://github.com/UKHD-NP/proteopy
      version: v0.1.1
      commit: 75b031b20837be74f75e3f2be47acb2148a52be7
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: UI-REP-EXPORT
      verdict: "not claimed"
      reason: "The tool offers no graphical or web interface and no configuration file; settings are Python function arguments, so no interface settings exist to record for rerunning without the interface. See 1."
  features:
    - label: "graphical configuration"
      status: "not found"
    - label: "web application"
      status: "not found"
    - label: "interactive result exploration"
      status: "found"
      implementation: "proteopy.pl.* plotting functions (e.g. pl.volcano, pl.completeness_per_var, pl.abundance_rank, pl.sample_correlation_matrix) called from Jupyter notebooks; the [usage] extra installs jupyterlab for notebook-centric workflows"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pl/__init__.py#L1-L39"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/pl.rst#L7-L8"
  new_features: []
  defects:
    - summary: "API reference documents proteopy.pl.volcano_plot, but proteopy.pl exports the function as volcano; volcano_plot is not exported from proteopy.pl (it lives in proteopy.utils.stat_tests), and the docstring examples call pp.pl.volcano_plot"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/pl.rst#L58-L65"
    - summary: "README links to two tutorial notebooks (workflow_protein-analysis_karayel-2020.ipynb, workflow_proteoform-inference_bludau-2021.ipynb under docs/tutorials/) that do not exist at this commit, and docs/sphinx/source/tutorials/workflow_protein-analysis_karayel-2020.ipynb is a symlink to a missing file"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L120-L126"
  not_run:
    - "Nothing was installed or executed; notebook outputs were read only from the committed .ipynb files, not re-run."
    - "The hosted documentation at proteopy.readthedocs.io was not consulted; network access was limited to cloning the component repository."
    - "Whether the broken tutorial symlinks and README links break the Sphinx docs build was not checked (no build was run)."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: proteopy
> Part: ui
> Components, each to be cloned at the given version:
> - proteopy: https://github.com/UKHD-NP/proteopy at v0.1.1
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin (installed at <repository>/skills/qpda-review).

# Method

- Components cloned: proteopy at 75b031b20837be74f75e3f2be47acb2148a52be7 (tag v0.1.1)
- Commands run, verbatim, with their exit status:
  - `env | grep PI_` — 0
  - `git clone --depth 1 --branch v0.1.1 https://github.com/UKHD-NP/proteopy src/proteopy` — 0
  - `git -C src/proteopy rev-parse HEAD && git -C src/proteopy log --oneline -1 && git -C src/proteopy describe --tags` — 0
  - `ls src/proteopy && cat src/proteopy/README.md | head -80` — 0
  - `find src/proteopy/proteopy -maxdepth 2 -type d; ls src/proteopy/docs; ls src/proteopy/tests` — 0
  - `rg -il "gui|gradio|streamlit|dash|shiny|flask|fastapi|jupyter|widget|app|plotly|bokeh|interactive|explorer|explore" src/proteopy --glob '!*.png' --glob '!*.svg' -l | head -50` — 0
  - `rg -in "gradio|streamlit|dash|shiny|flask|fastapi|panel|voila|ipywidgets|plotly|bokeh|holoviews" src/proteopy --glob '!*.ipynb' | head -40` — 0
  - `rg -in "interactive|web app|browser|notebook|jupyter|graphical" src/proteopy/README.md src/proteopy/docs/sphinx/source/index.rst src/proteopy/docs/sphinx/source/installation.rst | head -30` — 0
  - `ls src/proteopy/proteopy/pl src/proteopy/docs/tutorials; ls src/proteopy/docs/sphinx/source` — 0
  - `python3 -c "import json; nb=json.load(open('src/proteopy/docs/tutorials/proteodata_basics.ipynb')); ..."` — 0 (read-only JSON parse of a committed notebook to list its cells; no tool code executed)
  - `ls src/proteopy/docs/sphinx/source/api src/proteopy/docs/sphinx/source/tutorials; grep -rn "plot\." src/proteopy/docs/sphinx/source/api/index.rst` — 0
  - `nl -ba src/proteopy/proteopy/pl/__init__.py` — 0
  - `nl -ba src/proteopy/docs/sphinx/source/api/pl.rst | head -80` — 0
  - `grep -n "def volcano\|def differential_abundance_box\|volcano_plot" src/proteopy/proteopy/pl/stat_tests.py | head; nl -ba src/proteopy/proteopy/pl/stat_tests.py | sed -n '380,460p'` — 0
  - `rg -n "volcano_plot" src/proteopy/proteopy -g '*.py' | head; rg -n "def volcano_plot" src/proteopy/proteopy/utils/stat_tests.py src/proteopy/proteopy/utils/matplotlib.py` — 0
  - `nl -ba src/proteopy/proteopy/pl/stat_tests.py | sed -n '1,30p'; nl -ba src/proteopy/proteopy/pl/stat_tests.py | sed -n '340,380p'` — 0
  - `nl -ba src/proteopy/README.md | sed -n '44,60p'; nl -ba src/proteopy/README.md | sed -n '95,135p'; nl -ba src/proteopy/docs/sphinx/source/installation.rst | sed -n '45,65p'` — 0
  - `nl -ba src/proteopy/pyproject.toml | sed -n '34,50p'; nl -ba src/proteopy/docs/sphinx/source/tutorials/index.rst | head -40; ls src/proteopy/docs/tutorials src/proteopy/docs/sphinx/source/tutorials` — 0
  - `grep -n "pl\.\|plot\|volcano" src/proteopy/docs/sphinx/source/tutorials/workflow_protein-analysis_karayel-2020.ipynb | head -20` — 2 (symlink to a missing file)
  - `ls -la src/proteopy/docs/sphinx/source/tutorials/; find src/proteopy -name "workflow_*"` — 0
  - `git -C src/proteopy ls-files | grep -i "workflow\|tutorials"` — 0
  - `grep -n "pr\.pl\.\|sc\.plot\|volcano\|completeness\|abundance_rank\|sample_correlation" src/proteopy/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb | head -30` — 0
  - `sed -n '470,500p' src/proteopy/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb | nl -ba -v470; sed -n '1258,1292p' ... | nl -ba -v1258` — 0
  - `find src/proteopy/tests -name "*.py" | head -30; rg -ln "proteopy.pl|from proteopy import pl|pl\." src/proteopy/tests` — 0 (no matches in tests)
  - `rg -n "project\.scripts|console_scripts|__main__|argparse|click|typer" src/proteopy/pyproject.toml src/proteopy/proteopy -g '*.py' -g '*.toml'` — 1 (no matches: no CLI entry points)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

ProteoPy v0.1.1 is a code-first Python library: it ships no graphical interface, no web application and no CLI, so the UI part is essentially absent as an interface layer. What it does offer for interactive use is a documented set of plotting functions (`proteopy.pl.*`) exercised in Jupyter notebook tutorials, which lets users inspect QC, exploratory and statistical results interactively in a notebook session. The single criterion, UI-REP-EXPORT, is therefore "not claimed": there is no interface whose settings would need to be recorded for rerunning without the interface.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| UI-REP-EXPORT | not claimed | No graphical or web interface and no configuration file exists; settings are Python function arguments. See 1. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| graphical configuration | not found | |
| web application | not found | |
| interactive result exploration | found | [proteopy.pl plotting functions called from Jupyter notebooks](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pl/__init__.py#L1-L39), [API docs](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/pl.rst#L7-L8) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| none | |

# Details

## 1. UI-REP-EXPORT: no interface whose settings would need recording

The UI part covers interactive use, graphical or web. I searched the whole component for any interface layer: the dependency list in `pyproject.toml` contains only data-science packages (anndata, matplotlib, seaborn, scikit-learn, scipy, statsmodels, pandas, numpy, pyarrow, pooch, biopython, adjustText, packaging) — no GUI or web framework (gradio, streamlit, dash, shiny, flask, fastapi, panel, plotly, bokeh, ipywidgets) ([pyproject.toml L34-L48](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/pyproject.toml#L34-L48)); a repo-wide search for those framework names returned no code hits; there is no `[project.scripts]` console entry point and no argparse/click/typer/`__main__` anywhere in the package. A case-insensitive search for "gui/web/streamlit/shiny/interactive" in the README, docs news and AGENTS.md found no interface claims.

Settings in ProteoPy are therefore Python function arguments passed in code, and the natural record of an analysis is the script or notebook itself (the AnnData object plus code), not a set of interface settings. Since the tool claims no interface in this part, UI-REP-EXPORT ("settings chosen in the interface are recorded with the results and can be rerunning without the interface") does not apply and is judged "not claimed".

- [pyproject.toml dependencies](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/pyproject.toml#L34-L48)
- [no console scripts / optional-dependencies block](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/pyproject.toml#L50-L78)

## 2. Feature mapping: interactive result exploration found via pl.* functions and notebooks

The row "interactive result exploration" (lets users interactively inspect analysis results) is offered through the `proteopy.pl` module, which the API reference describes as "publication-ready visualizations for quality control, exploratory analysis, and statistical results" ([pl.rst L1-L8](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/pl.rst#L1-L8)). The module exports QC, metadata-exploration, clustering and statistics plotting functions ([pl/__init__.py L1-L39](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pl/__init__.py#L1-L39)), e.g. `volcano`, which visualizes differential abundance test results stored in `adata.varm` ([pl/stat_tests.py L353-L379](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pl/stat_tests.py#L353-L379)). The tool explicitly supports notebook-centric workflows via the `[usage]` extra (ipykernel, jupyterlab, scanpy) ([README L101-L107](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L101-L107), [installation.rst L50-L61](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/installation.rst#L50-L61)), and the tutorial notebooks in the repository inspect results step by step with these functions — e.g. `pr.pl.completeness_per_var(adata, zero_to_na=True)` ([karayel-2020 notebook L474-L476](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb#L474-L476)) and two `pr.pl.volcano(...)` result plots ([L1263-L1291](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb#L1263-L1291)). Exploration happens by writing/calling code in a notebook rather than through a dedicated interactive widget interface; the row's scope ("lets users interactively inspect analysis results") is met by this documented entry point.

Note: there are no tests for the `pl` module in `tests/` (only pp, read, tl, utils test files exist); this is recorded here for completeness and does not affect the feature status.

# Defects noticed

- The API reference lists `proteopy.pl.volcano_plot` under "Differential Analysis" ([pl.rst L58-L65](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/pl.rst#L58-L65)), but `proteopy/pl/__init__.py` exports the function as `volcano` ([pl/__init__.py L27-L30](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pl/__init__.py#L27-L30)); `volcano_plot` exists only in `proteopy.utils.stat_tests` ([utils/stat_tests.py L388](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/utils/stat_tests.py#L388)) and is not re-exported from `proteopy.pl`. The docstring examples in `pl/stat_tests.py` also call `pp.pl.volcano_plot(...)` ([pl/stat_tests.py L500-L519](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pl/stat_tests.py#L500-L519)), which would not resolve against the package's public namespace.
- The README's Tutorials section links to `docs/tutorials/workflow_protein-analysis_karayel-2020.ipynb` and `docs/tutorials/workflow_proteoform-inference_bludau-2021.ipynb` ([README L120-L126](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L120-L126)), but neither file exists at this commit (`git ls-files` shows only three notebooks under `docs/tutorials/`), and the symlink `docs/sphinx/source/tutorials/workflow_protein-analysis_karayel-2020.ipynb` points at a missing target.

# Not run

- Nothing was installed or executed; notebook outputs were read only from the committed `.ipynb` files, not re-run.
- The hosted documentation at proteopy.readthedocs.io was not consulted; network access was limited to cloning the component repository.
- Whether the broken tutorial symlinks and README links break the Sphinx docs build was not checked (no build was run).