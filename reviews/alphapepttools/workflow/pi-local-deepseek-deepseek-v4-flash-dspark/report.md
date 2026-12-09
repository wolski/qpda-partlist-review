---
title: "alphapepttools — Workflow: AI-assisted part review"
author: "AI-assisted review (pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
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
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: WRK-REP-RECORD
      verdict: "✗"
      reason: "The results produced by a run record neither the tool version, the analysis parameters nor the random seeds used; only metric/PCA values are stored in `.uns`. See 1."
    - criterion: WRK-REP-RERUN
      verdict: "✓"
      reason: "Determinism is shown by frozen-reference and reference-data tests and by correctness tests run with fixed random seeds. See 2."
    - criterion: WRK-STD-EXTTEST
      verdict: "✓"
      reason: "The notebook test workflow runs the tutorial and study notebooks end-to-end on example data. See 3."
  features:
    - label: full run without interaction, from a configuration file
      status: "not found"
    - label: container image (Docker, Apptainer)
      status: "not found"
    - label: pre-execution parameter validation
      status: "found"
      implementation: "Per-function input validation before processing: `tl.diff_exp_ttest` calls `validate_ttest_inputs`/`validate_layer`; `pp.impute_gaussian`/`impute_median`/`impute_knn` raise on all-missing features and NaN `group_column`; `io.AnnDataFactory.create_anndata` requires the intensity/feature/sample-id columns."
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L207-L209"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L122-L127"
    - label: re-entry or restart from any step
      status: "not found"
    - label: workflow manager integration (Nextflow, Snakemake)
      status: "not found"
  new_features: []
  defects:
    - summary: "`impute_median` documents that NaN `group_column` and all-missing features raise a `Warning`, but the implementation raises `ValueError`."
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L239-L244"
  not_run:
    - "No code of alphapepttools was installed or executed; tests, notebooks and scripts were read but not run. Whether the notebook suite passes on the example data was therefore not verified."
    - "The presence of a container image was checked only inside the cloned repository; no external registry or image was inspected."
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

qpda-review, from local plugin at 7341e1d8a615b5ce498bbdbc6b1340d7739532ad.

# Method

- Components cloned: alphapepttools at a72c02b051954b2bc63b8b3abf89d58c2fad7445 (`git clone --depth 1 --branch v0.5.1 https://github.com/MannLabs/alphapepttools src/alphapepttools`).
- Commands run, verbatim, with their exit status:
  - `git clone --depth 1 --branch v0.5.1 https://github.com/MannLabs/alphapepttools src/alphapepttools` → exit 0
  - `git -C src/alphapepttools rev-parse HEAD` → `a72c02b051954b2bc63b8b3abf89d58c2fad7445` (exit 0)
  - Read-only inspection (`ls`, `find`, `grep`, `rg`, `sed -n`, `nl -ba`, `python3 -c` JSON parsing of notebooks); all exit 0.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

alphapepttools is a Python library of "atomic" preprocessing, statistical, metrics and plotting functions that operate on AnnData objects; a full analysis is expressed as a sequence of function calls (documented in tutorial and study notebooks) rather than as a single orchestrated workflow. The workflow part is therefore offered in the sense that an end-to-end analysis can be run and is covered by end-to-end notebook tests, but the orchestration conveniences the part lists (configuration-file run, container image, workflow-manager integration, step re-entry) are absent, and results do not record the tool version, parameters or random seeds used.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| WRK-REP-RECORD | ✗ | Results (DataFrames/AnnData) record neither the tool version, the analysis parameters nor the random seeds used; only metric/PCA values are stored in `.uns`. See 1. |
| WRK-REP-RERUN | ✓ | Determinism is shown by frozen-reference and reference-data tests and by correctness tests run with fixed random seeds. See 2. |
| WRK-STD-EXTTEST | ✓ | The notebook test workflow runs the tutorial and study notebooks end-to-end on example data. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| full run without interaction, from a configuration file | not found | |
| container image (Docker, Apptainer) | not found | |
| pre-execution parameter validation | found | [per-function input validation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L207-L209), [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L122-L127) |
| re-entry or restart from any step | not found | |
| workflow manager integration (Nextflow, Snakemake) | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |

# Details

## 1. WRK-REP-RECORD: tool version, parameters and random seeds are not recorded with the results

The results returned by the analysis entry points carry only the analysis values, not provenance of the run. The differential-expression results are assembled as DataFrames with a fixed column contract that contains no version, no parameters and no seed. For the t-test path the output is built in `diff_exp_ttest` from the computed ratios, deltas, t-values, p-values and adjusted p-values, then standardized; the column list is the shared `DIFF_EXP_COLS`. The ebayes path assembles the same contract plus a `stat` column. Neither frame records the tool version, the function arguments (e.g. `min_valid_values`, `equal_var`, the contrast) beyond the `condition_pair` label, or any random seed.

For the AnnData outputs, the `uns` field is used to store PCA variance ratios and metric values (e.g. pooled CV / PMAD), but no run metadata is written. The AnnData object built by the factory stores the pivot of intensities plus optional `obs`/`var` columns, with no entry recording the alphapepttools version or the reader arguments. Random seeds do exist as function defaults (e.g. `impute_gaussian`'s `random_state=42`), but they are not stored anywhere in the output.

- [diff_exp_ttest result construction](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L257-L276)
- [DIFF_EXP_COLS contract](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/defaults.py#L11-L22)
- [ebayes result frame](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L616-L635)
- [AnnData creation without run metadata](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L199-L207)
- [`.uns` stores only metric values](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/metrics/feature_level.py#L387-L390) and [PCA variance](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/embeddings.py#L184-L187)

## 2. WRK-REP-RERUN: rerunning with the same inputs and parameters gives identical results, shown by tests

The tool pins exact outputs so that a re-run with the same inputs is shown to reproduce them. The differential-expression ebayes method has a frozen-reference regression test that asserts the result frame equals a stored expected frame, and a companion test that re-derives the numbers from `inmoose.limma`. The IO layer has integration tests that compare the reader output against stored reference parquet files with `assert_frame_equal`. The components that involve randomness are tested with fixed random seeds: Gaussian imputation uses `RANDOM_STATE = 42` to build its reference and the function's default is the same seed; PCA/embeddings and principal-component regression use `np.random.seed(42)` and `np.random.seed(0)` respectively.

This is component-level evidence rather than a single end-to-end "run the whole workflow twice and compare" test; the end-to-end notebook suite executes the notebooks but does not compare outputs to a stored reference. The reproducibility shown by the tests is nevertheless what the criterion asks for: same inputs and parameters reproduce the pinned results, including for the random steps.

- [frozen-reference test for diff_exp_ebayes](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/tl/test_diff_exp.py#L474-L504)
- [inmoose.limma oracle test](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/tl/test_diff_exp.py#L707-L736)
- [fixed seed for Gaussian imputation test](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_impute.py#L80-L86)
- [fixed seed for embeddings test](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/tl/test_embeddings.py#L10-L14)
- [fixed seed for principal-component regression test](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/metrics/test_principal_component_regression.py#L10-L13)
- [reference-data comparison for readers](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/integration/test_pg_reader.py#L40-L62)

## 3. WRK-STD-EXTTEST: end-to-end tests run the workflow on example data

The package runs its end-to-end analysis notebooks as tests. `tests/run_notebook_tests.sh` collects the `docs/notebooks` tutorial and study notebooks (excluding a few not-yet-public or extra-dependency notebooks) and executes them with `pytest --nbmake`, and the CI workflow `test_notebooks.yaml` invokes that script. These notebooks download example datasets via `apt.data.get_data` and walk a full analysis (data loading, metadata integration, QC/EDA, filtering, PCA, batch correction and, in the study notebooks, differential expression), so they run the workflow on example data.

- [notebook test runner](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/run_notebook_tests.sh#L1-L16)
- [notebook test CI workflow](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/.github/workflows/test_notebooks.yaml#L72-L75)

# Defects noticed

- [`impute_median`](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L239-L244) documents that a NaN `group_column` and a feature that is fully missing raise a `Warning`, but the code raises `ValueError` (lines 282-285 and the `_raise_on_nan_values` calls), contradicting the docstring.

# Not run

- No code of alphapepttools was installed or executed; tests, notebooks and scripts were read but not run. Whether the notebook suite passes on the example data was therefore not verified.
- The presence of a container image was checked only inside the cloned repository; no external registry or image was inspected.
- Only the `alphapepttools` component at `v0.5.1` was reviewed; other components named in the prompt (none) were not applicable.
