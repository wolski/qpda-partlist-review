---
title: "msmu — UI: AI-assisted part review"
author: "OpenAI Codex (AI-assisted, Codex / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: msmu
  part: ui
  components:
    - name: msmu
      repository: https://github.com/bertis-informatics/msmu
      version: v0.4.5
      commit: fafd424cfe6f96e45f34524878d6983b5c4d4d82
  harness: "Codex (version unavailable)"
  model: "GPT-6"
  skill: qpda-review
  verdicts:
    - criterion: UI-REP-EXPORT
      verdict: "not claimed"
      reason: "The interface supports result exploration only, with analysis parameters entered in Python. See 1."
  features:
    - label: graphical configuration
      status: "not found"
    - label: web application
      status: "not found"
    - label: interactive result exploration
      status: "found"
      implementation: "msmu.pl.plot_pca() and msmu.pl.plot_umap(), displayed with Figure.show()"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_plotting/_plots_embedding.py#L24-L56"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_plotting/_plots_embedding.py#L70-L95"
  new_features: []
  defects:
    - summary: "The visualization guide implies an index fallback for a missing obs_column, but an explicit missing name raises ValueError."
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_plotting/_utils.py#L210-L233"
  not_run:
    - "Plot rendering, hover behavior and HTML export in a browser or notebook were not exercised because the skill requires a source-only review."
    - "Processing replay, script export, examples and tests were not executed because the skill prohibits running the tool or installing its dependencies."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: msmu
> Part: ui
> Components, each to be cloned at the given version:
> - msmu: https://github.com/bertis-informatics/msmu at v0.4.5
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin.

# Method

- Components cloned: msmu at `fafd424cfe6f96e45f34524878d6983b5c4d4d82`
- Commands run, verbatim, with their exit status
  - `cat .agents/skills/qpda-review/SKILL.md; git status --short; ls -a` (exit 0 overall (git status 128))
  - `git clone --depth 1 --branch v0.4.5 https://github.com/bertis-informatics/msmu src/msmu` (exit 0)
  - `cat .agents/skills/qpda-review/references/report-template.md` (exit 0)
  - `rg -n 'ui|User interface' .agents/skills/qpda-review/references/partlist.md` (exit 0)
  - `sed -n '230,290p' .agents/skills/qpda-review/references/partlist.md` (exit 0)
  - `git -C src/msmu rev-parse HEAD` (exit 0)
  - `rg --files --hidden src/msmu -g '!.git'` (exit 0)
  - `ls -a .agents/skills/qpda-review` (exit 0)
  - `nl -ba src/msmu/docs/how-it-works/visualization.md` (exit 0)
  - `nl -ba src/msmu/docs/how-it-works/provenance.md` (exit 0)
  - `nl -ba src/msmu/README.md` (exit 0)
  - `nl -ba src/msmu/pyproject.toml` (exit 0)
  - `rg -n -i 'streamlit|shiny|gradio|dash\b|flask|fastapi|ipywidgets|FigureWidget|tkinter|pyqt|graphical|clickData|relayoutData|interactive|hovertemplate|def volcano|def pca' src/msmu/msmu src/msmu/docs src/msmu/tests src/msmu/README.md src/msmu/pyproject.toml -g '!*.svg' -g '!*.ipynb' -g '!*.tsv'` (exit 0)
  - `nl -ba src/msmu/msmu/_plotting/__init__.py` (exit 0)
  - `nl -ba src/msmu/msmu/_plotting/_plots_embedding.py` (exit 0)
  - `nl -ba src/msmu/tests/test_plotting_plots.py` (exit 0)
  - `nl -ba src/msmu/docs/installation.md` (exit 0)
  - `rg -n 'plot_dea|plot_volcano|write_html|updatemenus|uirevision|plot_pca|agent instructions|ignore previous' src/msmu/msmu src/msmu/docs src/msmu/tests -g '!*.svg' -g '!*.ipynb' -g '!script.py'` (exit 0)
  - `rg -l -i 'streamlit|gradio|ipywidgets|FigureWidget|updatemenus|write_html|clickData|relayoutData|plot_volcano|plot_pca' src/msmu/docs -g '*.ipynb'` (exit 0)
  - `nl -ba src/msmu/msmu/_plotting/_plots_statistics.py` (exit 0)
  - `rg -n 'def finalize_figure|__obs_idx__|copy\(' src/msmu/msmu/_plotting/_utils.py` (exit 0)
  - `rg -n 'def to_script|def replay|def get_log|_log' src/msmu/msmu/_core/_replay.py src/msmu/msmu/_provenance.py` (exit 0)
  - `nl -ba src/msmu/msmu/__init__.py` (exit 0)
  - `rg -n -i --max-columns 200 'streamlit|gradio|FigureWidget|updatemenus|clickData|relayoutData|plot_volcano|plot_pca' src/msmu/docs -g '*.ipynb'` (exit 0)
  - `sed -n '300,345p;525,560p' src/msmu/msmu/_plotting/_utils.py` (exit 0)
  - `sed -n '262,301p;419,452p' src/msmu/msmu/_core/_replay.py` (exit 0)
  - `rg -n '^' src/msmu/msmu/_plotting/_utils.py -g '_utils.py'` (exit 0)
  - `git -C src/msmu --no-optional-locks status --porcelain` (exit 0)
  - `rg -n --context 4 'history = get_log\(history\)|history = get_log\(mdata\) if' src/msmu/msmu/_core/_replay.py` (exit 0)
  - `rg -n --context 5 'if requested is not None|obs_df = mdata.obs.copy' src/msmu/msmu/_plotting/_utils.py` (exit 0)
  - `rg -n --context 6 'class PlotScatter' src/msmu/msmu/_plotting/_ptypes.py` (exit 0)
  - `rg -n --max-columns 150 'harness|model' harness.log` (exit 0)
  - `rg -o 'gpt-[a-zA-Z0-9._-]+|codex-cli [0-9.]+|"version":"[0-9.]+"' harness.log` (exit 1)
  - `rg -n --context 5 'def figure\(' src/msmu/msmu/_plotting/_ptypes.py` (exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

msmu provides interactive Plotly figures for exploring computed results, including PCA, UMAP and differential expression. Analysis is configured through Python, so the criterion for recording and replaying settings selected in a graphical interface is not claimed.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| UI-REP-EXPORT | not claimed | The interface supports result exploration only, with analysis parameters entered in Python. See 1. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| graphical configuration | not found | |
| web application | not found | |
| interactive result exploration | found | [Shared PCA and UMAP scatter implementation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_plotting/_plots_embedding.py#L24-L56), [PCA display and export documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_plotting/_plots_embedding.py#L70-L95), [UMAP display and export documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_plotting/_plots_embedding.py#L138-L172), [volcano plot](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_plotting/_plots_statistics.py#L58-L68), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_plotting/_plots_statistics.py#L20-L43) |

New features (no row yet):

none

# Details

## 1. UI-REP-EXPORT: Recording and replaying interface settings

The visualization guide exposes grouping, plot style and component selection as Python arguments. The PCA example computes the scores in Python and uses the returned Plotly figure for display or HTML export. The shared embedding builder adds point hover details using observation metadata and the plotted coordinates. The plotting tests assert that building figures leaves processing history unchanged. The package entry points and installation guide describe library and notebook use, with no graphical analysis setup or dedicated browser analysis application found in the reviewed source, documentation or tests.

The processing provenance guide documents how supported Python calls record their parameters with the MuData output. Replay and script export plan their work from that recorded history. The Plotly HTML export saves a figure for viewing, and the documented design does not provide an analysis configuration selected through a graphical interface for replay.

- [Visualization options](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/visualization.md#L1-L22)
- [Public package entry points](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/__init__.py#L49-L66)
- [Notebook use](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/installation.md#L41-L52)
- [PCA display and HTML export](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_plotting/_plots_embedding.py#L70-L95)
- [Embedding hover and figure construction](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_plotting/_plots_embedding.py#L24-L56)
- [Plotting history assertions](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_plotting_plots.py#L19-L39)
- [Processing history and recorded parameters](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/provenance.md#L1-L18)
- [Replay reads the recorded log](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_replay.py#L288-L296)
- [Script export reads the recorded log](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_replay.py#L420-L428)

# Defects noticed

- The visualization guide implies that a missing `obs_column` falls back to the observation index. An explicitly supplied absent column raises `ValueError`, as the plotting test also expects. [Guide](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/visualization.md#L7-L12), [column resolution](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_plotting/_utils.py#L210-L233), [test](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_plotting_plots.py#L79-L90)

# Not run

- Plot rendering, hover behavior and HTML export in a browser or notebook were not exercised because the skill requires a source-only review.
- Processing replay, script export, examples and tests were not executed because the skill prohibits running the tool or installing its dependencies.
