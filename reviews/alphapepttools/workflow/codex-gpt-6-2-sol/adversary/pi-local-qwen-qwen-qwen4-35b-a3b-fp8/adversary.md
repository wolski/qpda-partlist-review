---
title: "alphapepttools — Workflow: adversary review"
author: "Wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: alphapepttools
  part: workflow
  reviewed_report:
    harness: Codex
    model: GPT-6
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: WRK-REP-RECORD
      outcome: "confirmed"
      reason: "The cited output paths (DE result frame, imputation return, save_figure) attach no version, parameter set or seed. See 1."
    - criterion: WRK-REP-RERUN
      outcome: "confirmed"
      reason: "Only a seeded single-step reference test exists; no test or documented procedure compares identical full runs. See 2."
    - criterion: WRK-STD-EXTTEST
      outcome: "confirmed"
      reason: "contributing.md documents only the regular pytest suite; the notebook runner, its data needs and runtime are undocumented. See 3."
  feature_checks:
    - label: "end-to-end analysis notebooks"
      outcome: "confirmed"
      reason: "Study notebooks run full analyses end-to-end and tutorials.md documents them; the label is neutral and no existing row covers it. See 4."
  not_run:
    - "Notebook execution and external dataset availability were not checked, in line with the no-execution rule of this skill."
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

- Components cloned: alphapepttools at `a72c02b051954b2bc63b8b3abf89d58c2fad7445`
- Session read: the session is Codex JSONL; it shows the reviewer cloning the repo at v0.5.1 and then running only read-only inspection commands (`rg`, `grep`, `nl`, `sed`, `cat`, `ls`, `git rev-parse`, `git status`) over the skill references, README, docs, tests, CI workflows and notebooks, matching the report's Method list item for item; one FileChange writes `report.md`; nothing of the tool was installed or executed, and no instructions addressed to agents were found in the repository.
- Prompt check: "passed: the session's first user message equals the rendered prompt"

# Headline

All three verdicts of the report are confirmed against the pinned commit: every cited line range shows the claimed code, every cited link was opened by the session, and my own searches found no counter-evidence (no run-metadata recording, no identical-rerun test or procedure, no notebook-test documentation in the contributor guide). The single proposed new feature is confirmed and is not a duplicate of an existing part-list row. No false feature claims.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| WRK-REP-RECORD | ✗ | confirmed | The DE result frame, the imputation output and `save_figure` carry no tool version, full parameter set or seed. See 1. |
| WRK-REP-RERUN | ✗ | confirmed | The only determinism evidence is a seeded single-step test; no test or documented procedure establishes identical full-run results. See 2. |
| WRK-STD-EXTTEST | ✗ | confirmed | The contributor guide documents only the regular pytest suite; the notebook runner and its conditions are undocumented (G5.12 gap). See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| end-to-end analysis notebooks | confirmed | Study notebooks implement full analyses and tutorials.md documents them; neutral label, no duplicate row. See 4. |

# Details

## 1. WRK-REP-RECORD: no run metadata in the output paths

I opened all four cited links at the pinned commit. The CSF notebook cell at `study_01_biomarker_csf.ipynb` L1975-L1999 shows the analysis parameters living only in notebook source and a `de_results` frame built by joining gene annotations — no metadata record. `ebayes.py` L619-L635 builds the result frame from fixed columns (`condition_pair`, `protein`, `log2fc`, `p_value`, `fdr`, `method`, `stat`, ...); no version, parameter snapshot or seed column. `impute.py` L157-L184 writes the imputed matrix back into `adata.X`/layers and returns, attaching nothing. `figure.py` L742-L752 (`save_figure`) only creates directories, resolves DPI from config and calls `fig.savefig` — no sidecar metadata. I additionally searched `ebayes.py`, `impute.py` and `figure.py` for `__version__`, `version`, `sessioninfo`, `to_csv`, `json.dump` and `params`: no hits in `figure.py`/`impute.py` beyond the ones above, and no version-recording in the output paths. The session opened every cited range (nl/sed/grep with the matching ranges). The ✗ stands.

- [CSF analysis arguments and result table](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_01_biomarker_csf.ipynb#L1975-L1999)
- [Differential expression result columns](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L619-L635)
- [Imputation output](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L157-L184)
- [Figure saving implementation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pl/figure.py#L742-L752)

## 2. WRK-REP-RERUN: seeded step, but no identical-rerun demonstration

Verified at the pinned commit: `impute.py` L53-L85 shows `rng = np.random.default_rng(random_state)` with `random_state: int = 42` as the default of both `_impute_gaussian` (L20-L25) and `impute_gaussian` (L75-L84), so the report's "seeded" claim holds; the CSF notebook L1128-L1137 calls `apt.pp.impute_gaussian` without an explicit seed. `test_impute.py` L150-L156 (`test__impute_gaussian`) compares the seeded imputation against a stored reference with `np.all(..., np.isclose)` — a single-step tolerance test, not a full-run identity test. `run_notebook_tests.sh` L5-L16 runs each selected notebook once via `pytest --nbmake` with no output comparison. I searched the tests and docs for `twice|second run|determin|identical|rerun|re-run|same seed`: the only hits are unrelated (a comment about reference-data caching in `test_anndata.py`, prose about contrasts in `test_diff_exp.py`, and a notebook re-rendering responsibility in `contributing.md`); no test re-runs a workflow and compares outputs, and no documented rerun procedure exists. The session opened every cited range. The ✗ stands, and the reason correctly credits what is met (the seeded step).

- [CSF imputation and PCA cells](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_01_biomarker_csf.ipynb#L1128-L1137)
- [Default seed and random generator](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L53-L85)
- [Gaussian imputation reference test](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_impute.py#L150-L156)
- [Notebook test invocation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/run_notebook_tests.sh#L5-L16)

## 3. WRK-STD-EXTTEST: notebook CI exists, developer documentation does not describe it

Verified at the pinned commit: `tutorials.md` L5-L18 lists the five end-to-end study notebooks; `test_notebooks.yaml` L22-L41 specifies the platform/Python matrix and extras, and L62-L75 installs dependencies and invokes `./run_notebook_tests.sh`, which runs the non-excluded notebooks through `pytest --nbmake` (`run_notebook_tests.sh` L5-L16). So the extended tests do run under the common pytest framework in CI. However, `contributing.md` L147-L193 ("Writing tests" and "Continuous integration") describes only `hatch test`/`pytest` for the regular suite; my own `rg` over the whole file for `notebook|nbmake|run_notebook|IS_PYTEST|extended|runtime|memory|test` finds the only notebook-CI passage at L273-L276, which defers automatic notebook running to an unresolved scverse feature request and does not describe this repository's runner, its data-access needs, or runtime/memory conditions. The G5.12 gap the report names is real, and the session opened every cited range (nl of the workflow and runner, sed of contributing.md, rg over contributing.md). The ✗ stands.

- [End-to-end studies in the tutorial index](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/tutorials.md#L5-L18)
- [Notebook CI platform and extras](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/.github/workflows/test_notebooks.yaml#L22-L41)
- [Notebook CI invocation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/.github/workflows/test_notebooks.yaml#L62-L75)
- [Developer testing instructions](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/contributing.md#L147-L193)
- [Notebook CI deferral in the contributor guide](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/contributing.md#L273-L276)

## 4. New feature "end-to-end analysis notebooks": exists and is documented

The implementation exists at the pinned commit: the cited range `study_01_biomarker_csf.ipynb` L1975-L1999 shows a full analysis step (completeness filtering, differential expression with `apt.tl.diff_exp_ebayes`, result joining), and the same notebook's earlier cells (L218-L235 dataset loading, L2078-L2084 figure export) show the notebook runs end-to-end from data download to saved figures. The documentation link `tutorials.md` L5-L18 lists these notebooks under "End-to-end workflows ... analyse a dataset end-to-end". The label is neutral (names the method, not the tool's functions) and no existing part-list workflow row covers it — the closest row, "full run without interaction, from a configuration file", concerns configuration-file-driven execution, which this report records as not found. Confirmed.

- [CSF notebook analysis cells](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_01_biomarker_csf.ipynb#L1975-L1999)
- [Tutorials index](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/tutorials.md#L5-L18)

# Not run

- Notebook execution and external example-data availability were not checked, in line with the skill's no-execution rule; the report's own "Not run" entries match what I could verify statically.