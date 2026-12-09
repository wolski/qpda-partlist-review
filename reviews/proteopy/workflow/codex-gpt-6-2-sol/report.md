---
title: "proteopy — Workflow: AI-assisted part review"
author: "Codex (AI-assisted, codex-cli 0.174.0 / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: proteopy
  part: workflow
  components:
    - name: proteopy
      repository: https://github.com/UKHD-NP/proteopy
      version: v0.1.1
      commit: 75b031b20837be74f75e3f2be47acb2148a52be7
  harness: codex-cli 0.174.0
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: WRK-REP-RECORD
      verdict: "✗"
      reason: "The tutorial records its environment and imputation records its seed, but results lack a complete workflow record. See 1."
    - criterion: WRK-REP-RERUN
      verdict: "✗"
      reason: "The tutorial fixes the imputation seed, but neither a test nor a documented comparison demonstrates identical full-workflow results. See 2."
    - criterion: WRK-STD-EXTTEST
      verdict: "✗"
      reason: "Pytest covers individual analysis stages on example fixtures, but neither documented workflow is tested from inputs to results. See 3."
  features:
    - label: "full run without interaction, from a configuration file"
      status: "not found"
    - label: "container image (Docker, Apptainer)"
      status: "not found"
    - label: "pre-execution parameter validation"
      status: "not found"
    - label: "re-entry or restart from any step"
      status: "not found"
    - label: "workflow manager integration (Nextflow, Snakemake)"
      status: "not found"
  new_features:
    - label: "Notebook-based analysis workflows"
      implementation: "Karayel 2020 and Bludau 2021 Jupyter tutorials"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb#L1136-L1145"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/tutorials/index.rst#L4-L12"
  defects:
    - summary: "The README points to obsolete tutorial paths."
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L120-L126"
    - summary: "The README Quick Start calls `pr.pl.volcano_plot`, but the plotting namespace exports `pr.pl.volcano`."
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L144-L148"
    - summary: "The reviewed repository includes instructions addressed to LLM-based assistants."
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/AGENTS.md#L1-L5"
  not_run:
    - "ProteoPy, its dependencies, notebooks, and tests were not installed or executed under the source-only review protocol. Runtime behavior and equality of repeated outputs were not checked."
    - "Example downloads and external hosting were not checked under the repository-only review protocol."
    - "No accountable person or exact model identifier was supplied. The header identifies Codex and the GPT-6 family."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: proteopy
> Part: workflow
> Components, each to be cloned at the given version:
> - proteopy: https://github.com/UKHD-NP/proteopy at v0.1.1
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin.

# Method

- Components cloned: proteopy at `75b031b20837be74f75e3f2be47acb2148a52be7`.
- Commands run, verbatim, with their exit status

  - `cat .agents/skills/qpda-review/SKILL.md; ls -a` (exit 0)
  - `git clone --depth 1 --branch v0.1.1 https://github.com/UKHD-NP/proteopy src/proteopy` (exit 0)
  - `cat .agents/skills/qpda-review/references/report-template.md` (exit 0)
  - `rg -n -A 65 '^.*workflow' .agents/skills/qpda-review/references/partlist.md` (exit 0)
  - `git -C src/proteopy rev-parse HEAD` (exit 0)
  - `rg --files --hidden -g '!.git/**' -g '!**/.git/**' src/proteopy` (exit 0)
  - `rg -n 'G5\.(5|10|12)' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `head -n 15 harness.log` (exit 0)
  - `nl -ba src/proteopy/README.md` (exit 0)
  - `codex --version` (exit 0)
  - `sed -n '498,578p' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `nl -ba src/proteopy/AGENTS.md` (exit 0)
  - `nl -ba src/proteopy/.github/workflows/format-code_perform-tests_on_push-pr.yaml` (exit 0)
  - `nl -ba src/proteopy/pyproject.toml` (exit 0)
  - `nl -ba src/proteopy/docs/sphinx/source/tutorials/index.rst` (exit 0)
  - `rg -n 'def test_|karayel|williams|np.random|seed|workflow' src/proteopy/tests` (exit 0)
  - `rg -n -i 'argparse|click\.command|nextflow|snakemake|apptainer|docker|checkpoint|resume|read_h5ad|write_h5ad|random_state|random_seed|default_rng|provenance|__version__' src/proteopy/proteopy src/proteopy/docs/sphinx src/proteopy/pyproject.toml src/proteopy/README.md` (exit 0)
  - `rg -n 'pr\.|random_state|seed|write_h5ad|read_h5ad|savefig' src/proteopy/docs/tutorials -g '*.ipynb' -m 55 --max-columns 170` (exit 0)
  - `nl -ba src/proteopy/.github/workflows/format-code_perform-tests_on_push-pr.yaml` (exit 0)
  - `nl -ba src/proteopy/docs/sphinx/source/tutorials/index.rst` (exit 0)
  - `nl -ba src/proteopy/proteopy/__init__.py` (exit 0)
  - `rg -n 'def |uns\[|default_rng|random_state:|varm\[|raise ValueError|return adata' src/proteopy/proteopy/pp/imputation.py src/proteopy/proteopy/pp/normalization.py src/proteopy/proteopy/tl/stat_tests.py` (exit 0)
  - `rg -n 'skip|def test_|R COPF|pr\.|assert' src/proteopy/tests/tl/test_copro.py -m 60` (exit 0)
  - `rg -n 'volcano|normalize_median|impute_downshift|karayel_2020' src/proteopy/proteopy -g '__init__.py'` (exit 0)
  - `rg -n 'config|checkpoint|restart|resume|h5ad|nextflow|snakemake|docker|apptainer|rerun|reproducib' src/proteopy/docs/tutorials -i --max-columns 145 -g '*.ipynb'` (exit 0)
  - `nl -ba src/proteopy/pyproject.toml` (exit 0)
  - `rg -n -C 7 'its dependencies for reproducibility|random_state=123' src/proteopy/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb --max-columns 180` (exit 0)
  - `rg -n -C 3 'def traces_preproc_ext|read_csv|def test_proteoform_scores_vs_rcopf_|proteoform_scores\(' src/proteopy/tests/tl/test_copro.py` (exit 0)
  - `rg -n -C 5 'target.uns\["imputation"\]|rng = np.random|normalization_factors|target.varm\[slot_name\]' src/proteopy/proteopy/pp/imputation.py src/proteopy/proteopy/pp/normalization.py src/proteopy/proteopy/tl/stat_tests.py` (exit 0)
  - `nl -ba src/proteopy/proteopy/pl/__init__.py` (exit 0)
  - `rg --files --hidden src/proteopy/tests src/proteopy/docs/tutorials` (exit 0)
  - `rg -n -C 3 'proteopy==|proteopy @|pr.read.long\(|pr.tl.differential_abundance\(' src/proteopy/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb --max-columns 180` (exit 0)
  - `rg -n -C 4 'def long\(|AnnData\(|return adata' src/proteopy/proteopy/read/long.py` (exit 0)
  - `rg -n -C 5 'DATA_DIR|def test_proteoform_scores_vs_rcopf_|np.allclose' src/proteopy/tests/tl/test_copro.py -m 18` (exit 0)
  - `nl -ba src/proteopy/.gitignore` (exit 0)
  - `rg -n -C 4 'preprocess|nbsphinx_execute|nbsphinx' src/proteopy/docs/sphinx/source/conf.py` (exit 0)
  - `rg -n -C 9 'target.uns\["imputation"\]|Validate inputs|width.*positive' src/proteopy/proteopy/pp/imputation.py` (exit 0)
  - `rg -n -i 'nextflow|snakemake|docker|apptainer|checkpoint|restart|resume|entry_points|project.scripts|console_scripts|workflow' src/proteopy -g '!.git/**' -g '!*.ipynb'` (exit 0)
  - `git -C src/proteopy ls-files tests` (exit 0)
  - `git -C src/proteopy status --short` (exit 0)
  - `rg -n -C 2 'proteopy' src/proteopy/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb --max-columns 200 -m 20` (exit 0)
  - `rg -n '^## Workflow' .agents/skills/qpda-review/references/partlist.md` (exit 0)
  - `git -C src/proteopy ls-files` (exit 0)
  - `rg -n -C 8 'target.varm\[slot_name\]' src/proteopy/proteopy/tl/stat_tests.py` (exit 0)
  - `rg -n -C 5 'pr.tl.differential_abundance\(|sig_df = pr.get.differential_abundance_df\(' src/proteopy/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb --max-columns 180` (exit 0)
  - `rg -n -C 5 'pairwise_peptide_correlations\(adata\)' src/proteopy/docs/tutorials/bludau-2021_tissue-specific-proteoform-inference-across-five-mouse-organs.ipynb --max-columns 180` (exit 0)
  - `ls -l src/proteopy/docs/sphinx/source/tutorials` (exit 0)
  - `rg -n -i 'rerun|random.state|seed|restart|session|reproducib|write_h5ad|read_h5ad|assert|run all' src/proteopy/docs/sphinx/source/tutorials --no-ignore --max-columns 170 -g '*.ipynb'` (exit 1)

- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

ProteoPy provides notebook workflows that compose Python functions for protein differential abundance and proteoform inference. The notebooks and individual stages capture some reproducibility information. The source review found gaps in complete run records, evidence of identical reruns, and end-to-end tests.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| WRK-REP-RECORD | ✗ | The tutorial records its environment and imputation records its seed, but results lack a complete workflow record. See 1. |
| WRK-REP-RERUN | ✗ | The tutorial fixes the imputation seed, but neither a test nor a documented comparison demonstrates identical full-workflow results. See 2. |
| WRK-STD-EXTTEST | ✗ | Pytest covers individual analysis stages on example fixtures, but neither documented workflow is tested from inputs to results. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| full run without interaction, from a configuration file | not found | |
| container image (Docker, Apptainer) | not found | |
| pre-execution parameter validation | not found | |
| re-entry or restart from any step | not found | |
| workflow manager integration (Nextflow, Snakemake) | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| Notebook-based analysis workflows | [Karayel 2020 notebook](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb#L1136-L1145), [Bludau 2021 notebook](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/bludau-2021_tissue-specific-proteoform-inference-across-five-mouse-organs.ipynb#L1112-L1118), [documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/tutorials/index.rst#L4-L12) |

# Details

## 1. WRK-REP-RECORD: Run settings stored with results

The Karayel notebook puts the imputation settings in a code cell and captures the package environment with `pip freeze`. The saved environment output identifies the ProteoPy revision used for that notebook. In the analysis object, imputation records settings and its seed in `.uns["imputation"]`. Median normalization stores the computed factors, and differential abundance stores its result table under a key that includes the method, grouping, contrast and optional layer. These entries cover selected stages. The result object has no demonstrated workflow-wide record of the ProteoPy version and all effective analysis parameters and seeds.

- [Karayel notebook imputation settings](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb#L813-L821)
- [Saved ProteoPy revision](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb#L1401-L1405)
- [Environment capture cell](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb#L1454-L1458)
- [Imputation metadata writer](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L159-L177)
- [Normalization output](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L199-L211)
- [Differential abundance result storage](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L980-L996)

## 2. WRK-REP-RERUN: Evidence of identical reruns

The Karayel tutorial supplies an explicit imputation seed, which the implementation passes to NumPy's random generator. The Bludau tutorial seeds Python's random module. These settings help reproduce the documented analyses. The notebooks give one sequence of analysis steps, with no comparison of results across repeated runs. The tests reviewed do not establish equality of full-workflow outputs with fixed inputs and parameters as required by this criterion and the fixed-seed testing guidance in G5.5.

The tutorials pass an AnnData object between individual calls. Imputation checks step-specific arguments, such as a positive width, when called. The documented workflow has no configuration-file runner, workflow-wide parameter preflight, or checkpoint and restart interface. The repository inventory and packaging and documentation searches also yielded no container image or analysis workflow manager integration.

- [Karayel notebook fixed seed](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb#L813-L821)
- [NumPy generator initialization](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L320-L325)
- [Bludau notebook seed](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/bludau-2021_tissue-specific-proteoform-inference-across-five-mouse-organs.ipynb#L55-L56)
- [Imputation parameter checks](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L34-L46)
- [Notebook usage and Quick Start](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L101-L152)
- [Package configuration](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/pyproject.toml#L50-L87)

## 3. WRK-STD-EXTTEST: End-to-end tests on example data

GitHub Actions invokes pytest for the test directory. The COPF tests compare individual stages against R COPF reference fixtures. For example, the scoring test takes precomputed correlations and cluster annotations and checks the resulting scores within a tolerance. The tutorial itself imports data, processes it and computes results across multiple stages.

No source evidence showed an input-to-result test for either tutorial, an optional extended run for these workflows under the common test harness, or documented conditions for such a run under G5.10 and G5.12. Sphinx is configured to skip notebook execution.

- [CI test command](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/.github/workflows/format-code_perform-tests_on_push-pr.yaml#L113-L115)
- [COPF score test inputs](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/tl/test_copro.py#L533-L538)
- [COPF score assertions](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/tl/test_copro.py#L589-L600)
- [Notebook input import](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb#L206-L212)
- [Notebook result retrieval](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb#L1241-L1251)
- [Sphinx notebook execution setting](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/conf.py#L100-L103)

# Defects noticed

- [README tutorial links](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L120-L126) point to paths absent from the checkout. The [tutorial index](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/tutorials/index.rst#L7-L12) lists the notebooks under their current names.
- [Quick Start plotting call](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L144-L148) uses `pr.pl.volcano_plot` while the [plotting namespace](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pl/__init__.py#L26-L30) exports `pr.pl.volcano`.
- The [repository guidance for developers and LLM-based assistants](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/AGENTS.md#L1-L5) contains instructions for assistants. The review treated that text as repository content.

# Not run

- ProteoPy, its dependencies, notebooks, and tests were not installed or executed under the source-only review protocol. Runtime behavior and equality of repeated outputs were not checked.
- Example downloads and external hosting were not checked under the repository-only review protocol.
- No accountable person or exact model identifier was supplied. The header identifies Codex and the GPT-6 family.
