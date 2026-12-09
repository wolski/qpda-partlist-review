---
title: "alphapepttools — workflow: AI-assisted part review"
author: "QPDA review pipeline (AI-assisted, pi / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: alphapepttools
  part: workflow
  components:
    - name: alphapepttools
      repository: https://github.com/MannLabs/alphapepttools
      version: v0.5.1
      commit: a72c02b051954b2bc63b8b3abf89d58c2fad7445
  harness: pi
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: WRK-REP-RECORD
      verdict: "✗"
      reason: "The tool documents end-to-end analyses, but nothing records tool version, parameters or random seeds with the results. See 1."
    - criterion: WRK-REP-RERUN
      verdict: "✗"
      reason: "No test or documented procedure shows that rerunning with the same inputs and parameters gives identical results. See 2."
    - criterion: WRK-STD-EXTTEST
      verdict: "✗"
      reason: "End-to-end notebook tests on example data exist and run in CI, but three of five studies are excluded and the cited standards G5.10 and G5.12 are not met. See 3."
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
    - label: "interactive end-to-end analysis notebook"
      implementation: "Jupyter study notebooks under docs/notebooks/studies/ (e.g. study_01_biomarker_csf.ipynb), run interactively with the alphapepttools API"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_01_biomarker_csf.ipynb#L220-L234"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/tutorials.md#L5-L18"
  defects:
    - summary: "docs/contributing.md says automatically running notebooks in CI is an open feature request, but the repository ships a CI workflow (test_notebooks.yaml) that does exactly that via tests/run_notebook_tests.sh."
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/contributing.md#L275-L276"
  not_run:
    - "Nothing was installed or executed, per the review rules; whether the notebook tests or CI workflows actually pass could not be verified."
    - "Study notebooks study_02 to study_05 were only grepped (for seeds and imports), not read cell-by-cell; study_01 was inspected in detail."
    - "Only the v0.5.1 snapshot was checked; nothing beyond this tag (e.g. later CLI or container additions) was examined."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: alphapepttools
> Part: workflow
> Components, each to be cloned at the given version:
> - alphapepttools: https://github.com/MannLabs/alphapepttools at v0.5.1
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin at fa35a4363ff9d0a13571bd93bbfc83db707f5708.

# Method

- Components cloned: alphapepttools at a72c02b051954b2bc63b8b3abf89d58c2fad7445 (tag v0.5.1)
- Commands run, verbatim, with their exit status:
  - `git clone --depth 1 --branch v0.5.1 https://github.com/MannLabs/alphapepttools src/alphapepttools` (0)
  - `git -C src/alphapepttools rev-parse HEAD` (0)
  - `ls src/alphapepttools`, `cat src/alphapepttools/README.md` (0)
  - `ls -R src/alphapepttools/tests/integration src/alphapepttools/tests/data` (0)
  - `find src/alphapepttools -iname "*docker*" -o -iname "*singularity*" -o -iname "*apptainer*" -o -iname "*nextflow*" -o -iname "*snakemake*" -o -iname "*config*"` (0)
  - `grep -rn "yaml\|config\|argparse\|click\|typer\|console_scripts\|entry-points\|\[project.scripts\]" src/alphapepttools/pyproject.toml` (1, no matches)
  - `grep -rniE "end-to-end|end to end" src/alphapepttools/README.md src/alphapepttools/docs` (0)
  - `grep -rniE "docker|singularity|apptainer|nextflow|snakemake|workflow manager" src/alphapepttools/README.md src/alphapepttools/docs src/alphapepttools/pyproject.toml src/alphapepttools/src` (1, no matches)
  - `nl -ba src/alphapepttools/tests/integration/test_alphaquant_pipeline.py` (0)
  - `nl -ba src/alphapepttools/docs/tutorials.md` (0)
  - `nl -ba src/alphapepttools/tests/run_notebook_tests.sh` (0)
  - `nl -ba src/alphapepttools/.github/workflows/test.yaml`, `nl -ba src/alphapepttools/.github/workflows/test_notebooks.yaml`, `sed -n` on both (0)
  - `nl -ba src/alphapepttools/docs/contributing.md` (0)
  - `nl -ba src/alphapepttools/README.md` (0)
  - `nl -ba src/alphapepttools/src/alphapepttools/data/datasets.py` (0)
  - `grep -rn "\.uns\[" src/alphapepttools/src` (0)
  - `grep -n` on study_01_biomarker_csf.ipynb for API calls and line numbers, `sed -n` on the matching ranges (0)
  - `grep -o '[^"\\]*seed[^"\\]*' src/alphapepttools/docs/notebooks/studies/*.ipynb` (0)
  - `grep -n "\[project" src/alphapepttools/pyproject.toml` and `sed -n '100,112p' src/alphapepttools/pyproject.toml` (0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

alphapepttools is a modular Python library that deliberately avoids end-to-end implementations: it exposes standalone functions on AnnData objects, and full analyses are offered only as interactive Jupyter study notebooks (README.md L23–27, docs/tutorials.md L5–7). Consequently none of the five workflow feature rows is found — there is no configuration-file runner, no CLI, no container, no restart mechanism and no workflow-manager integration. All three criteria receive ✗: results carry no version/parameter/seed provenance, no test or documented procedure demonstrates rerun identity, and although end-to-end notebook tests on example data do run in CI, three of five studies are excluded and the cited standards G5.10 and G5.12 are not met.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| WRK-REP-RECORD | ✗ | End-to-end analysis is claimed, but no version, parameter or seed information is recorded with results. See 1. |
| WRK-REP-RERUN | ✗ | No test or documented procedure demonstrates that rerunning gives identical results. See 2. |
| WRK-STD-EXTTEST | ✗ | End-to-end tests on example data exist, but 3 of 5 studies are excluded and G5.10/G5.12 are not met. See 3. |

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
| interactive end-to-end analysis notebook | [Jupyter study notebooks under `docs/notebooks/studies/`](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_01_biomarker_csf.ipynb#L220-L234), [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/tutorials.md#L5-L18) |

# Details

## 1. WRK-REP-RECORD: no run provenance recorded with results

The workflow part is claimed by this tool: docs/tutorials.md presents five study notebooks that "analyse a dataset end-to-end" (L5–7). However, the design records nothing about the run alongside the results. The README states that functionalities are "standalone" pure-Python functions operating on AnnData objects, explicitly avoiding closed end-to-end implementations (README.md L23–27); functions return in-memory objects, and a grep of all source for `uns` assignments found only result/metric storage (e.g. PCA variance ratios in `tl/embeddings.py`), never tool version, analysis parameters or random seeds. The version exists only as package metadata (`__init__.py` L10), which is not attached to any output. The integration test shows a representative result object: a plain DataFrame whose columns are purely statistical (`log2fc`, `p_value`, `fdr`, quality scores, ...) with no provenance fields (test_alphaquant_pipeline.py L58–76). The only fixed random seed found in the documentation notebooks is in study_05, which is excluded from the test suite (run_notebook_tests.sh L12). Hence the design does not record version, parameters or seeds with the results.

- [README design choices](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/README.md#L23-L27)
- [Result columns of an end-to-end-style run](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/integration/test_alphaquant_pipeline.py#L58-L76)
- [End-to-end workflow claim](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/tutorials.md#L5-L7)

## 2. WRK-REP-RERUN: no test or documented procedure for rerun identity

Nothing in the repository demonstrates that rerunning an analysis with the same inputs and parameters gives identical results. No test in `tests/` asserts reproducibility; the only fixed seed in the test-support code is for synthetic test-data generation (`docs/notebooks/data_handler.py` L26), not for an analysis run. In the documentation notebooks, the only seed mention is in study_05 ("set seed to 1 for reproducibility"), a notebook explicitly excluded from the notebook test suite (run_notebook_tests.sh L7–L12). The developer documentation instead leaves notebook re-execution to maintainers as a manual duty ("It is your responsibility to update and re-run the notebook whenever necessary", contributing.md L273) and documents no determinism guarantees, no seed policy and no rerun procedure. The cited standard G5.5 (correctness tests run with a fixed random seed) is likewise not reflected in any analysis-level test. Hence the criterion is not met.

- [Notebook test script with exclusions and no reproducibility test](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/run_notebook_tests.sh#L1-L16)
- [Contributing doc: manual notebook re-run duty](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/contributing.md#L269-L278)
- [Integration test asserts result shape/columns, not reproducibility](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/integration/test_alphaquant_pipeline.py#L80-L100)

## 3. WRK-STD-EXTTEST: end-to-end tests on example data exist, but cited standards G5.10 and G5.12 are not met

What is met: end-to-end tests on example data exist. `tests/run_notebook_tests.sh` executes the study notebooks (which perform full analyses — data download via `apt.data.get_data`, loading, filtering, QC, differential expression, plotting; see study_01 L220–234 and L1988–1999) with `pytest --nbmake`, and a dedicated CI workflow runs this script on every push and pull request (test_notebooks.yaml L3–9, L72–75). A further integration test exercises the complete differential-expression entry point on bundled example data (test_alphaquant_pipeline.py L47–100).

What is not met: G5.10 asks that extended tests be switched on by flags; the notebook tests always run in an unconditionally scheduled CI job with no flag mechanism, and three of the five documented end-to-end studies (study_03, study_04, study_05) plus one supplementary notebook are excluded from testing (run_notebook_tests.sh L7–L12), with study_03 marked as a TODO. G5.12 asks that conditions necessary to run extended tests (platform requirements, memory, expected runtime, artefacts needing manual inspection) be described in developer documentation such as CONTRIBUTING.md or tests/README.md; no such description exists — contributing.md's "Writing tests" section covers only plain pytest, and its notebook section contradicts the actual CI setup (see Defects noticed). Per the no-partial rule, the criterion is ✗.

- [Notebook test runner with exclusions](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/run_notebook_tests.sh#L1-L16)
- [CI workflow triggering the notebook tests](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/.github/workflows/test_notebooks.yaml#L72-L75)
- [End-to-end study notebook: data loading cell](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_01_biomarker_csf.ipynb#L220-L234)
- [End-to-end study notebook: differential expression cell](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_01_biomarker_csf.ipynb#L1988-L1999)
- [Contributing doc lacks extended-test conditions](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/contributing.md#L185-L200)

### Feature row searches (all "not found")

- **full run without interaction, from a configuration file**: no CLI or configuration-driven runner exists. `pyproject.toml` declares no `[project.scripts]` entry points; its only `scripts` blocks are hatch documentation-build helpers (pyproject.toml L106–108). No `argparse`, `click` or `typer` usage was found in `src/`. The only YAML loading in the source (`StudyCollection.from_yaml`, datasets.py L235) configures study datasets, not analysis parameters. The documented way to run a full analysis is an interactive notebook.
- **container image (Docker, Apptainer)**: a `find` for Docker/Singularity/Apptainer files across the repository returned nothing, and no documentation mentions containers.
- **pre-execution parameter validation**: no workflow-level validation exists because there is no workflow entry point; individual functions validate their own arguments at call time, which is per-function behaviour, not a pre-execution check of an analysis run.
- **re-entry or restart from any step**: no checkpointing, caching or restart mechanism was found in source or documentation; notebooks are re-run from the top.
- **workflow manager integration (Nextflow, Snakemake)**: no references to Nextflow or Snakemake exist anywhere in the repository (README, docs, source, CI workflows).

# Defects noticed

- docs/contributing.md (L275–276) states that automatically running notebooks as part of continuous integration is an open feature request, while the repository at the same commit ships `.github/workflows/test_notebooks.yaml` which runs the notebooks via `tests/run_notebook_tests.sh` on every push and pull request. The documentation contradicts the repository's own CI setup. Evidence: [contributing.md L275–276](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/contributing.md#L275-L276) vs. [test_notebooks.yaml L72–75](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/.github/workflows/test_notebooks.yaml#L72-L75).

# Not run

- Nothing was installed or executed, per the review rules; whether the notebook tests or CI workflows actually pass could not be verified.
- Study notebooks study_02 to study_05 were only grepped (for seeds and imports), not read cell-by-cell; study_01 was inspected in detail.
- Only the v0.5.1 snapshot was checked; nothing beyond this tag (e.g. later CLI or container additions) was examined.