---
title: "proteopy — Workflow: AI-assisted part review"
author: "AI-assisted review (pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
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
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: WRK-REP-RECORD
      verdict: "✗"
      reason: "Some steps record parameters and seeds, but the ProteoPy version is never recorded and not every step records its parameters. See 1."
    - criterion: WRK-REP-RERUN
      verdict: "✗"
      reason: "random_state seeds are provided and used in the tutorial, but no test or documented procedure demonstrates identical rerun. See 2."
    - criterion: WRK-STD-EXTTEST
      verdict: "✗"
      reason: "The suite is unit-level; no end-to-end test runs the workflow on example data, and no extended-test flag is defined. See 3."
  features:
    - label: full run without interaction, from a configuration file
      status: "not found"
    - label: container image (Docker, Apptainer)
      status: "not found"
    - label: pre-execution parameter validation
      status: "not found"
    - label: re-entry or restart from any step
      status: "not found"
    - label: workflow manager integration (Nextflow, Snakemake)
      status: "not found"
  new_features: []
  defects:
    - summary: "README tutorial links point to notebook paths that do not exist at those paths; two symlinks under docs/sphinx/source/tutorials/ are broken."
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L122-L127"
    - summary: "README claims 'all processing steps tracked in a single object', but only some steps store metadata and the tool version is not recorded."
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L43-L44"
  not_run:
    - "No code was executed. Nothing of ProteoPy or its dependencies was installed; the tests, tutorials and notebooks were read, not run."
    - "The tutorials (Jupyter notebooks) were read as text; whether their code cells run to completion could not be checked."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
> Tool: proteopy
> Part: workflow
> Components, each to be cloned at the given version:
> - proteopy: https://github.com/UKHD-NP/proteopy at v0.1.1
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin at `<repository>/skills/qpda-review/SKILL.md`.

# Method

- Components cloned: `proteopy` at commit `75b031b20837be74f75e3f2be47acb2148a52be7` (tag `v0.1.1`, an annotated tag resolved to this commit).
- Commands run, verbatim, with exit status:
  - `git clone --depth 1 --branch v0.1.1 https://github.com/UKHD-NP/proteopy src/proteopy` — exit 0 (warning: `refs/tags/v0.1.1` is annotated, not a commit; detached HEAD).
  - `git -C src/proteopy rev-parse HEAD` — exit 0, printed `75b031b20837be74f75e3f2be47acb2148a52be7`.
  - `find`, `ls`, `grep`, `rg`, `nl -ba`, `wc -l`, `test -e`, `python3 -c` (read-only JSON parsing of notebooks), `date +%Y-%m-%d`, `pi --version`, `env | grep -iE '^PI_'` — all exit 0; read-only inspection only.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

ProteoPy is a Python library that exposes the functions for each analysis step (`read`, `pp`, `tl`, `pl`) and documents a full protein-level workflow in a tutorial notebook, but it does not provide any workflow orchestration: there is no command-line entry point, no configuration file, no container image, no workflow-manager integration, no re-entry/restart, and no workflow-level pre-execution parameter validation. Its test suite is unit-level, with no end-to-end workflow test; reproducibility metadata is recorded for only some steps and the tool version is never recorded.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| WRK-REP-RECORD | ✗ | Some steps record parameters and seeds, but the ProteoPy version is never recorded and not every step records its parameters. See 1. |
| WRK-REP-RERUN | ✗ | `random_state` seeds are provided and used in the tutorial, but no test or documented procedure demonstrates identical rerun. See 2. |
| WRK-STD-EXTTEST | ✗ | The suite is unit-level; no end-to-end test runs the workflow on example data, and no extended-test flag is defined. See 3. |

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
| (none) | |

Note: individual functions do validate their inputs at the start of each call — e.g. `check_proteodata(adata)` ([imputation.py](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L301)) and parameter type/range checks ([stat_tests.py](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L812-L879)) — but there is no workflow-level pre-execution parameter validation, because the tool exposes no configurable workflow run.

# Details

## 1. WRK-REP-RECORD: Tool version, parameters and random seeds recorded with the results

The tool stores per-step metadata for some steps. `impute_downshift` records `.uns["imputation"]` with `method`, `downshift`, `width`, `group_by`, `random_state`, `n_imputed`, `pct_imputed` ([imputation.py](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L159-L181)), and this is documented in the docstring ([imputation.py](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L254-L262)). `normalize_median` stores `.uns["normalization_factors"]` ([normalization.py](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L202-L209)).

However, the ProteoPy version is never written to any result object: `__version__` is defined only in the package init ([__init__.py](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/__init__.py#L6)) and is not propagated into `.uns`, `.varm` or any output. Nor do all steps record their parameters: `differential_abundance` stores a DataFrame in `.varm` keyed by `method;group_by;design[;layer]`, and that key omits `multitest_correction`, `alpha`, `setup`, `fill_na`, `space` and `force` ([stat_tests.py](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L978-L989)). The criterion is therefore only partly met: parameters and seeds are recorded for some steps but not the tool version, and not systematically across steps.

## 2. WRK-REP-RERUN: Rerunning with the same inputs and parameters gives identical results

The design provides the mechanism for determinism: `impute_downshift` accepts a `random_state` seed (default `42`) and passes it to a NumPy `default_rng` ([imputation.py](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L192), [imputation.py](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L244-L245)), and the protein-level tutorial fixes `random_state=123` for imputation ([karayel-2020 notebook](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb#L813-L821)).

But there is no test that reruns with identical inputs and parameters and checks identical results, and no documented procedure for doing so. The test suite contains no `random_state`/`seed`/`default_rng` usage at all (searched `tests/`), so the fixed-seed correctness-test recommendation (G5.5) is not exercised. The criterion is therefore not met: the seed is offered, but identical rerun is neither tested nor demonstrated.

## 3. WRK-STD-EXTTEST: End-to-end tests run the workflow on example data

The test suite is unit-level and per-function. It covers filtering ([test_filtering.py](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_filtering.py#L212-L216)), quantification ([test_quantification.py](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_quantification.py#L113-L117)), COPF inference ([test_copro.py](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/tl/test_copro.py#L136-L140)), AnnData validation ([test_anndata.py](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/utils/test_anndata.py#L10-L14)), parsers ([test_parsers.py](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/utils/test_parsers.py#L15-L19)) and data structures ([test_data_structures.py](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/utils/test_data_structures.py#L4-L8)). No test chains data import → preprocessing → differential abundance on example data: `tests/read/` contains only an empty `__init__.py` and no test uses `datasets`, `diann`, `long`, or the `read` module. The CI runs `pytest -v -s tests/` ([workflow](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/.github/workflows/format-code_perform-tests_on_push-pr.yaml#L113-L115)) and defines no extended-test flag. The criterion (G5.10, G5.12) is not met.

# Defects noticed

- README tutorial links point to notebook paths that do not exist at those paths: `docs/tutorials/workflow_protein-analysis_karayel-2020.ipynb` and `docs/tutorials/workflow_proteoform-inference_bludau-2021.ipynb` ([README.md](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L122-L127)). The actual notebooks live under `docs/tutorials/` under different names, and the corresponding symlinks `docs/sphinx/source/tutorials/workflow_protein-analysis_karayel-2020.ipynb` and `docs/sphinx/source/tutorials/proteoform-inference_bludau-2021_reproduction.ipynb` are broken (their targets do not exist).
- README claims "Reproducible analyses with all processing steps tracked in a single object" ([README.md](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L43-L44)), but there is no generic mechanism tracking every processing step; only some steps store metadata (e.g. imputation, normalization factors, clustering, COPF), and the tool version is never recorded.

# Not run

- Nothing of ProteoPy was installed or executed; tests, tutorials and notebooks were read, not run. All evidence is source-traced.
- The tutorial Jupyter notebooks were read as text; whether their code cells run to completion, and whether they reproduce the figures they claim, could not be checked.
- The CI workflow itself was not executed; only its configuration was read.
