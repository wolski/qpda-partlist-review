---
title: "proteopy — Workflow: AI-assisted part review"
author: "qpda unattended run (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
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
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: WRK-REP-RECORD
      verdict: "✗"
      reason: "Only the imputation step records its parameters and random seed with the object; the tool version is never written to results and other steps (e.g. differential abundance) do not record their parameters. See 1."
    - criterion: WRK-REP-RERUN
      verdict: "✗"
      reason: "No test compares two runs for identical results and no documented rerun procedure exists; the stochastic step has a default seed but determinism is not demonstrated. See 2."
    - criterion: WRK-STD-EXTTEST
      verdict: "✗"
      reason: "Tests are per-function unit tests plus a COPF step-chain compared to stored reference output; no test runs the documented import-to-results workflow on example data, and the end-to-end tutorial notebooks are never executed. See 3."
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
  new_features: []
  defects:
    - summary: "README links to tutorial notebook filenames that do not exist in the repository at this commit"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L122-L126"
  not_run:
    - "The tool's code, tests and tutorial notebooks were not installed or executed (skill rule: source-traced reading only)."
    - "The tag-to-commit correspondence of v0.1.1 was not verified against the remote: git warned at clone time that 'refs/tags/v0.1.1 cb12c680c17f933f0e5540ee15ce5deca3cc5ac6 is not a commit', while the checkout landed on commit 75b031b20837be74f75e3f2be47acb2148a52be7 ('Bump version: 0.1.0 → 0.1.1')."
    - "Whether the stored tutorial notebook outputs still match the v0.1.1 code was not checked; notebooks are not executed during documentation build (nbsphinx_execute = 'never')."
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

qpda-review, from local plugin (<repository>/skills/qpda-review).

# Method

- Components cloned: proteopy at 75b031b20837be74f75e3f2be47acb2148a52be7
- Commands run, verbatim, with their exit status:
  - `git clone --depth 1 --branch v0.1.1 https://github.com/UKHD-NP/proteopy src/proteopy` (exit 0, with a warning that the tag object is not a commit; checkout landed on 75b031b)
  - `git -C src/proteopy rev-parse HEAD; git -C src/proteopy log -1 --oneline; ls src/proteopy` (exit 0)
  - `find src/proteopy -type f | sort` (exit 0)
  - multiple `grep -rn`, `nl -ba`, `sed -n`, `wc -l` read-only inspections of README.md, AGENTS.md, HISTORY.md, pyproject.toml, .github/workflows/, docs/, proteopy/ and tests/ (all exit 0)
  - one `python3 -c` invocation that only parsed a JSON notebook file to list its cells (exit 0); no tool code was imported or run
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

ProteoPy is a Python library that exposes its proteomics analysis as functions on an AnnData object rather than as a runnable workflow: there is no command-line entry point, no configuration file, no container image, no restart mechanism and no workflow-manager integration, so all five feature rows of this part are not found. End-to-end runs exist only as tutorial notebooks in the documentation, which are never executed by tests or by the docs build. Consequently the reproducibility criteria fail: run parameters and the random seed are recorded only for the imputation step, no test or documented procedure demonstrates identical reruns, and no end-to-end test runs the workflow on example data.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| WRK-REP-RECORD | ✗ | Imputation records its parameters and seed in `.uns["imputation"]`, but the tool version is never recorded with results and other steps record no parameters. See 1. |
| WRK-REP-RERUN | ✗ | No test compares repeated runs and no documented rerun procedure exists. See 2. |
| WRK-STD-EXTTEST | ✗ | No end-to-end test runs the workflow on example data; only per-function unit tests and a COPF step-chain against stored references exist. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| full run without interaction, from a configuration file | not found | |
| container image (Docker, Apptainer) | not found | |
| pre-execution parameter validation | not found | |
| re-entry or restart from any step | not found | |
| workflow manager integration (Nextflow, Snakemake) | not found | |

Notes on the not-found rows:

- **full run without interaction, from a configuration file**: `pyproject.toml` declares no console-script entry points and no CLI/argument-parsing dependency; the package exposes only library functions ([pyproject.toml L1-L87](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/pyproject.toml#L1-L87)). The full analysis is documented as a sequence of function calls in tutorial notebooks ([README L120-L126](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L120-L126)), not driven by a configuration file.
- **container image (Docker, Apptainer)**: no Dockerfile, Singularity/Apptainer definition or container recipe exists anywhere in the tree at this commit.
- **pre-execution parameter validation**: individual functions do validate their arguments up front before processing (e.g. [imputation.py L30-L70](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L30-L70) called at [L314-L318](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L314-L318), and `check_proteodata()` mandated by [AGENTS.md L232-L258](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/AGENTS.md#L232-L258)), but there is no workflow-level validation of a set of analysis parameters before processing begins, because no non-interactive full-run entry point exists to validate against.
- **re-entry or restart from any step**: the tool advertises "all processing steps tracked in a single object" ([README L19-L23](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L19-L23)), but proteopy itself provides no checkpoint, resume or restart mechanism; persistence is the generic AnnData capability of the upstream framework.
- **workflow manager integration (Nextflow, Snakemake)**: the only pipeline file is a GitHub Actions CI workflow running lint and pytest ([format-code_perform-tests_on_push-pr.yaml L109-L115](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/.github/workflows/format-code_perform-tests_on_push-pr.yaml#L109-L115)); no Nextflow or Snakemake integration exists.

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| none | |

# Details

## 1. WRK-REP-RECORD: run provenance recorded with results

The only place where run parameters and the random seed are written to the result object is the downshift imputation step: `_store_downshift_imputation_metadata` writes `.layers["imputation_mask_X"]` and `.uns["imputation"]` containing `method`, `width`, `downshift`, `group_by`, `random_state`, `n_imputed` and `pct_imputed` ([imputation.py L159-L181](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L159-L181)), and `normalize_median` stores the computed normalization factors in `.uns["normalization_factors"]` ([normalization.py L200-L211](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L200-L211)).

Beyond these two steps, nothing records the run with the results. The tool version exists only as the package constant `__version__` ([`proteopy/__init__.py` L6](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/__init__.py#L6)) and no code writes it into an AnnData object (a repository-wide search for `__version__` usage outside its definition found no hits). `differential_abundance` stores its result tables in `adata.varm` but does not record its `method`, `setup`, `multitest_correction` or `alpha` with them ([stat_tests.py L622-L640](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L622-L640)). The criterion is half met (parameters and seed for one stochastic step) but the tool version and the parameters of the other steps are not recorded, so the verdict is ✗.

- [imputation.py metadata writer](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L159-L181)
- [normalization.py factors](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L200-L211)
- [`__version__` constant](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/__init__.py#L6)
- [differential_abundance signature and result location](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L622-L640)

## 2. WRK-REP-RERUN: identical results on rerun

The criterion requires that rerunning with the same inputs and parameters gives identical results, shown by a test or a documented procedure. No test in the repository compares two runs of the same function for equality; the test suite consists of per-function unit tests against hand-built expectations ([test_filtering.py](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_filtering.py#L212-L240), [test_quantification.py](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_quantification.py#L113-L146)) and COPF comparisons against stored reference outputs. There is no test file for imputation, normalization or differential abundance at all (the `tests/` tree contains only `pp/test_filtering.py`, `pp/test_quantification.py`, `tl/test_copro.py` and `utils/` tests).

The single stochastic step, `impute_downshift`, defaults to `random_state=42` ([imputation.py L184-L193](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L184-L193)), builds its generator via `np.random.default_rng(random_state)` ([L320-L323](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L320-L323)) and documents that `None` gives a non-deterministic run ([L244-L246](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L244-L246)); developer guidance says "For stochastic operations, fix random seeds" ([AGENTS.md L425-L430](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/AGENTS.md#L425-L430)). These make a seeded rerun plausible, but neither a test nor a documented procedure demonstrates identical results, which the criterion requires. Verdict ✗.

- [test_filtering.py unit tests](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_filtering.py#L212-L240)
- [impute_downshift seed default](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L184-L193)
- [AGENTS.md seeding convention](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/AGENTS.md#L425-L430)

## 3. WRK-STD-EXTTEST: end-to-end tests on example data

The test suite exercised by CI (`pytest -v -s tests/`, [CI workflow L113-L115](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/.github/workflows/format-code_perform-tests_on_push-pr.yaml#L113-L115)) contains: unit tests of individual filtering and quantification functions on synthetic matrices; utility tests; and `tests/tl/test_copro.py`, which runs the four COPF proteoform-inference steps (pairwise correlations, dendograms, cluster assignment, proteoform scores) on the bundled mouse-tissue example data and compares the results to stored rCOPF reference outputs ([test_copro.py L136-L158](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/tl/test_copro.py#L136-L158), [L533-L600](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/tl/test_copro.py#L533-L600)). That chain starts from a pre-processed traces file, not from a data import, and it does not cover the documented protein-level workflow.

The documented full workflow (data import → QC → filtering → normalization → imputation → differential abundance) is exercised only in the tutorial notebook [karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb#L209-L209), which calls `pr.read.long()` at [L209](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb#L209-L209) and `pr.tl.differential_abundance()` at [L1140](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb#L1140-L1140). That notebook is documentation, not a test: the Sphinx build never executes notebooks ([conf.py L100-L102](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/conf.py#L100-L102), `nbsphinx_execute = 'never'`), and pytest collects nothing under `docs/`. There is no test importing from `proteopy.read`, no test of normalization, imputation or differential abundance, and no flag-gated extended-test framework or documentation of extended-test conditions as G5.10 and G5.12 would require. Verdict ✗.

- [CI pytest step](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/.github/workflows/format-code_perform-tests_on_push-pr.yaml#L113-L115)
- [COPF test against stored rCOPF references](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/tl/test_copro.py#L136-L158)
- [nbsphinx never executes notebooks](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/conf.py#L100-L102)
- [tutorial end-to-end notebook, read.long call](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb#L209-L209)

# Defects noticed

- README.md links the two tutorials to notebook files `workflow_protein-analysis_karayel-2020.ipynb` and `workflow_proteoform-inference_bludau-2021.ipynb` ([README.md L122-L126](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L122-L126)), but neither file exists in the repository at this commit; the actual notebooks are `karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb`, `bludau-2021_tissue-specific-proteoform-inference-across-five-mouse-organs.ipynb` and `proteodata_basics.ipynb` under `docs/tutorials/`. The documentation therefore points to non-existent artifacts.

# Not run

- The tool's code, tests and tutorial notebooks were not installed or executed (skill rule: nothing of the tool is run); all findings are from reading source, tests and documentation.
- The tag-to-commit correspondence of `v0.1.1` could not be verified: `git clone` warned that `refs/tags/v0.1.1 cb12c680c17f933f0e5540ee15ce5deca3cc5ac6 is not a commit`, while the shallow checkout resolved to commit `75b031b20837be74f75e3f2be47acb2148a52be7` ("Bump version: 0.1.0 → 0.1.1", package version `0.1.1` in `pyproject.toml` and `proteopy/__init__.py`). Whether this commit is the intended target of the tag was not checked against the remote.
- Whether the stored outputs in the tutorial notebooks reflect the v0.1.1 code was not checked, since notebooks are not executed by the documentation build.