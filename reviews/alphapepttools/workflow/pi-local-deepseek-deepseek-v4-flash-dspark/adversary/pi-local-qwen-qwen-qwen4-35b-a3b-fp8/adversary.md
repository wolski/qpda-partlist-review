---
title: "alphapepttools — Workflow: adversary review"
author: "wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: alphapepttools
  part: workflow
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: WRK-REP-RECORD
      outcome: "confirmed"
      reason: "No run metadata (version, parameters, seeds) is written to results; all cited ranges show only analysis values. See 1."
    - criterion: WRK-REP-RERUN
      outcome: "confirmed"
      reason: "Frozen-reference, oracle and fixed-seed tests exist at the cited lines and were opened by the session. See 2."
    - criterion: WRK-STD-EXTTEST
      outcome: "confirmed"
      reason: "The notebook test script and its CI invocation exist as cited and execute the end-to-end notebooks on downloaded example data. See 3."
  feature_checks:
    - label: pre-execution parameter validation
      outcome: "confirmed"
      reason: "Validation calls exist at the cited lines and the linked docstring documents them; each claimed validator does what the implementation text says. See 4."
  not_run:
    - "Whether the test suite or notebook tests actually pass was not checked; no tool code was installed or executed, per the adversary rules."
    - "External container registries and workflow-manager ecosystems were not inspected; only the cloned repository was searched, matching the report's own limitation."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: alphapepttools
> Part: workflow
> Components, each to be cloned at the given version:
> - alphapepttools: https://github.com/MannLabs/alphapepttools at v0.5.1
>
> Inputs in ./input/: report.md (the review), session.jsonl (the session that produced it), prompt_check.txt (result of the mechanical prompt check).
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: alphapepttools at a72c02b051954b2bc63b8b3abf89d58c2fad7445 (`git clone --depth 1 --branch v0.5.1 https://github.com/MannLabs/alphapepttools src/alphapepttools`)
- Session read: the session (104 tool calls) shows the reviewer cloned the repository at v0.5.1, then read only: skill and part-list references, README, `__init__.py`, docs (`index.md`, `tutorials.md`, `api.md`), source files (`tl/diff_exp/ttest.py`, `tl/diff_exp/ebayes.py`, `tl/defaults.py`, `tl/utils.py`, `tl/embeddings.py`, `io/anndata_factory.py`, `metrics/feature_level.py`, `pp/impute.py`, `pp/_utils.py`, `_utils.py`, `data/datasets.py`), tests (`tests/tl/test_diff_exp.py`, `tests/pp/test_impute.py`, `tests/tl/test_embeddings.py`, `tests/metrics/test_principal_component_regression.py`, `tests/integration/test_pg_reader.py`, `tests/integration/test_alphaquant_pipeline.py`, `tests/integration/test_anndata.py`, `tests/run_notebook_tests.sh`), CI workflows (`test.yaml`, `test_notebooks.yaml`), and notebook JSON parsed with `python3 -c` (read-only inspection of notebook cell sources, not execution). Grep/find sweeps for docker/container/snakemake/nextflow/config-file/session-info/seed/version metadata were run. The session shows no installation and no execution of any alphapepttools code, matching the report's claim.
- Prompt check: "passed: the session's first user message equals the rendered prompt" (from `input/prompt_check.txt`)

# Headline

All three verdicts are confirmed (WRK-REP-RECORD ✗, WRK-REP-RERUN ✓, WRK-STD-EXTTEST ✓) and the one found feature (pre-execution parameter validation) is confirmed; there are no false feature claims. Every cited evidence line range was opened and matches what the report says is there, and the session shows the reviewer actually opened each of them. The report's single noticed defect (impute_median docstring says `Warning` where the code raises `ValueError`) is also accurate at the pinned commit, though defects are outside the adversary checks.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| WRK-REP-RECORD | ✗ | confirmed | No result frame or `.uns` entry records tool version, parameters or seeds; all six cited ranges show exactly what the report claims. See 1. |
| WRK-REP-RERUN | ✓ | confirmed | Frozen-reference, inmoose-oracle, reference-parquet and fixed-seed tests exist at the cited lines and were opened by the session. See 2. |
| WRK-STD-EXTTEST | ✓ | confirmed | `tests/run_notebook_tests.sh` executes the tutorial/study notebooks with `pytest --nbmake` and the CI workflow calls it; the notebooks download example data and run full analyses. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| pre-execution parameter validation | confirmed | `validate_ttest_inputs`/`validate_layer` are called before processing in `diff_exp_ttest`, the impute functions raise on the claimed inputs, and the linked docstring section documents the validation. See 4. |

# Details

## 1. WRK-REP-RECORD: no run provenance is stored with results

Checked each cited range against the clone at a72c02b. `diff_exp_ttest` builds its result frame from ratios/deltas/t/p/padj and sample counts only (ttest.py L257-276); the shared column contract `DIFF_EXP_COLS` (defaults.py L11-22) contains no version, parameter or seed column; `diff_exp_ebayes` assembles the same contract plus `stat` (ebayes.py L616-635); `AnnDataFactory.create_anndata` builds the AnnData from the pivot plus optional obs/var columns with no run metadata (anndata_factory.py L199-207); `.uns` stores only metric values (feature_level.py L387-390) and PCA variance ratios (embeddings.py L184-187). As counter-evidence I also swept the whole `src/` tree for writes of `uns[` keys, `session_info`, version or parameter records: nothing writes run provenance anywhere. The only version string is the package-level `__version__` from importlib metadata, which is never written to results. The reviewer's grep sweeps (e.g. `uns\[.*version|uns\[.*param|uns\[.*seed`) returned no hits, consistent with my own. The ✗ verdict stands.

- [diff_exp_ttest result construction](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L257-L276)
- [DIFF_EXP_COLS contract](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/defaults.py#L11-L22)
- [ebayes result frame](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L616-L635)
- [AnnData creation without run metadata](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L199-L207)
- [.uns stores only metric values](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/metrics/feature_level.py#L387-L390) and [PCA variance](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/embeddings.py#L184-L187)

## 2. WRK-REP-RERUN: determinism is shown by tests

Checked all six cited test ranges. `test_diff_exp_ebayes` (test_diff_exp.py L474-504) asserts `assert_frame_equal` against a stored expected frame; `test_diff_exp_ebayes_matches_inmoose_limma_reference` (L707-736) compares against a direct `inmoose.limma` chain; the Gaussian-imputation fixture builds its reference with `RANDOM_STATE = 42` via `np.random.default_rng` (test_impute.py L80-86) and the function's default is `random_state: int = 42` (impute.py L81, L24 is the `_impute_gaussian` default); the embeddings fixture uses `np.random.seed(42)` (test_embeddings.py L10-14) and the principal-component-regression fixture `np.random.seed(0)` (test_principal_component_regression.py L10-13); `test_pg_reader.py` L40-62 compares reader output against stored reference parquet files with `assert_frame_equal`. The report honestly flags that this is component-level rather than one end-to-end double-run comparison; the criterion asks for "shown by a test or documented procedure" (standard G5.5: correctness tests run with a fixed random seed), and the cited tests satisfy it. The session shows every one of these files was opened. The ✓ verdict stands.

- [frozen-reference test for diff_exp_ebayes](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/tl/test_diff_exp.py#L474-L504)
- [inmoose.limma oracle test](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/tl/test_diff_exp.py#L707-L736)
- [fixed seed for Gaussian imputation test](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_impute.py#L80-L86)
- [fixed seed for embeddings test](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/tl/test_embeddings.py#L10-L14)
- [fixed seed for principal-component regression test](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/metrics/test_principal_component_regression.py#L10-L13)
- [reference-data comparison for readers](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/integration/test_pg_reader.py#L40-L62)

## 3. WRK-STD-EXTTEST: end-to-end notebook tests run the workflow on example data

`tests/run_notebook_tests.sh` (L1-16) finds all notebooks under `docs/notebooks`, excludes study_03/study_04/study_05/supplementary_02 with documented reasons, and runs them with `python -m pytest --nbmake`; `.github/workflows/test_notebooks.yaml` L72-75 invokes that script in CI. I verified the claim that the notebooks walk a full analysis and use example data: `apt.data.get_data` appears in all tutorial and study notebooks that are not excluded, and the cell sources of `tutorial_01_basic_workflow.ipynb` show data loading, metadata integration, QC/filtering (`filter_data_completeness`, `filter_by_metadata`), imputation, batch correction (`scanpy_pycombat`), PCA and plotting; `study_01_biomarker_csf.ipynb` additionally calls differential-expression functions. The session shows the reviewer parsed these notebook sources with read-only `python3 -c` JSON inspection. The ✓ verdict stands.

- [notebook test runner](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/run_notebook_tests.sh#L1-L16)
- [notebook test CI workflow](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/.github/workflows/test_notebooks.yaml#L72-L75)

## 4. pre-execution parameter validation: exists and does what the label says

The part-list scope is "Checks analysis parameters before processing begins." At ttest.py L207-209, `validate_ttest_inputs` and `validate_layer` are called before any computation; `validate_ttest_inputs` (tl/utils.py L165 onward) checks the between column, comparison tuple, group existence and minimum sample counts, and `validate_layer` (defined in `_utils.py` L35) checks the layer exists. The impute claims hold: `impute_median` raises `ValueError` on a NaN `group_column` (impute.py L282-285) and on all-missing features via `_raise_on_nan_values` (which raises `ValueError`, pp/_utils.py L52-65); `impute_gaussian` does the same via `_raise_on_nan_values` (L161-177); `create_anndata` requires the intensity, feature-id and sample-id columns (anndata_factory.py L177-186). The documentation link (impute.py L122-127) is the `Raises` section of the `impute_gaussian` docstring, which documents exactly these validation errors. This is per-function validation at library entry points rather than a separate pre-flight step, but the row's scope does not require orchestration-level validation, so the feature is confirmed.

- [validate_ttest_inputs / validate_layer call](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L207-L209)
- [Raises docstring of impute_gaussian](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L122-L127)
- [_raise_on_nan_values raises ValueError](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/_utils.py#L52-L65)
- [create_anndata column validation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L177-L186)

# Not run

- Whether the test suite or the notebook tests actually pass was not checked; per the adversary rules no tool code was installed or executed, so the report's "not verified whether the notebook suite passes" limitation could not be lifted either.
- External container registries, Docker/Apptainer images and workflow-manager ecosystems were not inspected; only the cloned repository at the pinned commit was searched, consistent with the report's own limitation.
- The "not found" feature entries (configuration-file run, container image, re-entry, workflow-manager integration) were not checked, per the skill's instruction that only found and new features are checked; my independent grep sweeps for docker/container/snakemake/nextflow/checkpoint/resume in the clone found nothing contradicting them.