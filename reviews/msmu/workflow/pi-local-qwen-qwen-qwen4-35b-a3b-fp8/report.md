---
title: "msmu — workflow: AI-assisted part review"
author: "qpda review harness operator (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: msmu
  part: workflow
  components:
    - name: msmu
      repository: https://github.com/bertis-informatics/msmu
      version: v0.4.5
      commit: fafd424cfe6f96e45f34524878d6983b5c4d4d82
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: WRK-REP-RECORD
      verdict: "✗"
      reason: "Parameters and tool version are recorded with the results, but no random seed is settable or recorded for the randomised permutation engine. See 1."
    - criterion: WRK-REP-RERUN
      verdict: "✗"
      reason: "Replay with hash verification gives identical reruns for MuData workflows and is shown by tests, but randomised permutation results are unseeded, so identical parameters cannot guarantee identical results. See 2."
    - criterion: WRK-STD-EXTTEST
      verdict: "✓"
      reason: "End-to-end tutorial notebooks are symlinked into the test suite and executed by pytest via nbval on the bundled example data in CI. See 3."
  features:
    - label: "full run without interaction, from a configuration file"
      status: "not found"
    - label: "container image (Docker, Apptainer)"
      status: "not found"
    - label: "pre-execution parameter validation"
      status: "found"
      implementation: "mm.tl.run_de validates all analysis arguments via _validate_run_de_args before any computation; mm.pv.replay validates the whole recorded plan (input files, recorded hashes, random_state, parameter signatures) before executing any call"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L404-L407 and https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L463-L495 and https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_replay.py#L228-L251"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L360-L362"
    - label: "re-entry or restart from any step"
      status: "unclear"
      note: "History and state persist in the MuData object and its .h5mu file and survive a save/reload (provenance.md L3-L5; test_replay.py L161-L195), so processing can in principle continue from an intermediate object; but replay only reruns a workflow from its original file readers (_replay.py L172-L178) and no documentation describes resuming or re-entering at an intermediate step, so the row only partly matches."
    - label: "workflow manager integration (Nextflow, Snakemake)"
      status: "not found"
  new_features:
    - label: "provenance record of the analysis history"
      implementation: "recorded provenance of supported processing calls in mdata.uns[\"_log\"], exposed via mm.pv.get_log()"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L526-L551"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/provenance.md#L12-L23"
    - label: "verified replay and script export of a recorded workflow"
      implementation: "mm.pv.replay(), mm.pv.to_script(), mm.pv.to_env()"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_replay.py#L262-L294"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/provenance.md#L70-L89"
  defects:
    - summary: "tests/test_tutorial_flashlfq.ipynb is a symlink to docs/tutorials/flashlfq.ipynb, which does not exist at this tag, so the intended end-to-end test of the FlashLFQ tutorial cannot run"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_tutorial_flashlfq.ipynb#L1"
  not_run:
    - "The tool, its tests and its notebooks were not installed or executed; in particular it was not verified that the nbval notebook tests actually execute in CI (a Jupyter kernel requirement is not explicit in the dev dependency extra) or that the dev-branch data URLs the tutorials download currently resolve."
    - "The published documentation site (bertis-informatics.github.io/msmu) was not consulted; only the documentation in the repository at the checked-out commit was read."
    - "Modules outside the workflow part (statistical correctness of normalization, DEA engines, readers) were not audited beyond what the workflow criteria required."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: msmu
> Part: workflow
> Components, each to be cloned at the given version:
> - msmu: https://github.com/bertis-informatics/msmu at v0.4.5
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin at 7341e1d8a615b5ce498bbdbc6b1340d7739532ad (qpda-partlist-review working copy).

# Method

- Components cloned: msmu at fafd424cfe6f96e45f34524878d6983b5c4d4d82 (tag v0.4.5; the tag object bb13d348 is annotated, the checked-out commit is fafd424c).
- Commands run, verbatim, with their exit status (all exit 0 unless noted):
  - `git clone --depth 1 --branch v0.4.5 https://github.com/bertis-informatics/msmu src/msmu`
  - `git -C src/msmu rev-parse HEAD`
  - `ls -la src/msmu`, `ls src/msmu/msmu src/msmu/docs src/msmu/tests`, `ls -R src/msmu/.github src/msmu/data`, `ls -la src/msmu/tests/ | grep -i "tutorial\|tutorual"`, `ls -la src/msmu/docs/tutorials/`
  - `find src/msmu -iname "*docker*" -o -iname "*singularity*" -o -iname "*apptainer*" -o -iname "*nextflow*" -o -iname "*snakemake*" -o -iname "*.yaml" -o -iname "*.yml" | grep -v .git` (no container/workflow-manager files found)
  - `grep -rn "seed" src/msmu/msmu --include="*.py"`, `grep -rn "random_state\|seed\|numpy.random\|np.random" ...`, `grep -rn "seed" src/msmu/tests/*.py`, `grep -rn "seed" src/msmu/docs/tutorials/*.ipynb src/msmu/tests/*.ipynb` (exit 1: no seed in tutorials/tests notebooks)
  - `grep -rni "docker\|apptainer\|singularity\|nextflow\|snakemake\|command.line\|CLI\b" src/msmu/README.md src/msmu/docs src/msmu/CHANGELOG.md src/msmu/msmu` (exit 1: no matches)
  - `grep -rn "cli\|console_scripts\|argparse\|click\|typer\|fire\b" src/msmu/msmu src/msmu/pyproject.toml` (no CLI entry points)
  - `nl -ba` / `grep -n` reads of: `README.md`, `pyproject.toml`, `.github/workflows/release.yml`, `docs/installation.md`, `docs/how-it-works/provenance.md`, `docs/how-it-works/data.md`, `docs/how-it-works/dea.md`, `docs/tutorials/dda-lfq.ipynb`, `docs/tutorials/dda-tmt.ipynb`, `docs/tutorials/dia-lfq.ipynb`, `docs/tutorials/dea.ipynb`, `docs/tutorials/verification.ipynb`, `msmu/_core/_replay.py`, `msmu/_core/_provenance.py`, `msmu/_statistics/_permutation.py`, `msmu/_statistics/_permutation_core.py`, `msmu/_tools/_dea.py`, `msmu/_tools/_umap.py`, `msmu/_tools/_pca.py`, `tests/conftest.py`, `tests/test_replay.py`
  - `git -C src/msmu ls-files docs/tutorials tests | grep -i "flashlfq\|ipynb"` (showed the broken symlink target is absent from the tag)
  - `test -e src/msmu/tests/test_tutorial_flashlfq.ipynb && echo EXISTS || echo BROKEN` → BROKEN
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

msmu is a Python library, not a workflow engine: a full analysis is driven interactively through function calls on a `MuData` object, with no CLI, configuration file, container image, or workflow-manager integration. What it does offer in this part is unusually strong provenance: every supported call records parameters, environment and content hashes, and `mm.pv.replay()` can rerun and hash-verify a recorded workflow, demonstrated by tests. The two reproducibility criteria fail on one shared gap — the randomised permutation engine draws from the unseeded global NumPy RNG with no seed parameter or record — while end-to-end tests do run the full tutorial workflows on example data in CI.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| WRK-REP-RECORD | ✗ | Parameters and tool version are recorded, but no random seed is settable or recorded for the randomised engine. See 1. |
| WRK-REP-RERUN | ✗ | Hash-verified replay gives identical reruns for MuData workflows (shown by tests), but unseeded randomised permutation results break "same parameters → identical results". See 2. |
| WRK-STD-EXTTEST | ✓ | Tutorial notebooks run the full workflow on example data as pytest tests (nbval) in CI. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| full run without interaction, from a configuration file | not found | |
| container image (Docker, Apptainer) | not found | |
| pre-execution parameter validation | found | [`run_de` argument validation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L404-L407), [`replay` plan validation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_replay.py#L228-L251), [docstring](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L360-L362) |
| re-entry or restart from any step | unclear | History survives `.h5mu` save/reload ([test](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_replay.py#L161-L195)), so continuation from an intermediate object is possible, but [replay only restarts from the original file readers](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_replay.py#L172-L178) and no documentation describes resuming at an intermediate step. |
| workflow manager integration (Nextflow, Snakemake) | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| provenance record of the analysis history | [`log_provenance` decorator writing `mdata.uns["_log"]`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L526-L551) |
| verified replay and script export of a recorded workflow | [`mm.pv.replay()`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_replay.py#L262-L294) |

# Details

## 1. WRK-REP-RECORD: versions and parameters are recorded, random seeds are not

The provenance design records a lot with the results. Every supported processing call records "the function and its parameters, including defaults", input/output references and content hashes, execution times, and the Python/package environment ([provenance.md L12-L18](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/provenance.md#L12-L18)). The environment record contains the version of every installed distribution — including `msmu` itself — plus the `msmu` source commit and dirty state ([_provenance.py L395-L427](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L395-L427)), and even records `PYTHONHASHSEED` and thread settings when set ([_provenance.py L430-L451](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L430-L451)).

The random-seed element of the criterion is not met. The randomised permutation engine generates its label splits from the unseeded global NumPy RNG — `np.random.permutation` with no seed argument ([_permutation_core.py L33-L37](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_permutation_core.py#L33-L37)) — and `run_de` exposes no seed parameter ([_dea.py L340-L356](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L340-L356)); a package-wide grep found no seeding of the global RNG anywhere in `msmu/`. The only stochastic user-facing knob is `random_state` on `umap` ([_umap.py L25](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_umap.py#L25)) and `pca` (default `0`, [_pca.py L22](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_pca.py#L22)), which is recorded as a call parameter but defaults to unseeded for UMAP. Version and parameters are therefore recorded, random seeds are not — half of the criterion, hence ✗.

- [provenance.md — Recorded information](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/provenance.md#L12-L23)
- [_provenance.py — environment record](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L395-L451)
- [_permutation_core.py — unseeded randomised splits](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_permutation_core.py#L33-L37)

## 2. WRK-REP-RERUN: hash-verified replay is tested and works, but randomised results are not reproducible

The tool's rerun mechanism is real and tested. `mm.pv.replay()` "rerun[s] a file-backed workflow" from its recorded history and, with the default `verify=True`, checks input and output content hashes at every step ([_replay.py L262-L294](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_replay.py#L262-L294)); the documented procedure is described in [provenance.md L70-L89](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/provenance.md#L70-L89) and demonstrated in the verification tutorial. The tests assert that a rerun yields byte-identical content: `compute_hash(result) == compute_hash(original)` after replay, after an H5MU save/reload roundtrip, and after executing a generated script ([test_replay.py L39-L49](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_replay.py#L39-L49), [L161-L195](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_replay.py#L161-L195)). The design also enforces G5.5-style seeding where replay can encounter randomness: replay refuses any recorded `pca`/`umap` call without a recorded integer `random_state` ([_replay.py L241-L242](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_replay.py#L241-L242), tested by [test_replay.py L198-L206](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_replay.py#L198-L206)), and the verification tutorial states this requirement ([verification.ipynb L45-L50](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/verification.ipynb#L45-L50)).

What is not met: the criterion's property — same inputs and parameters give identical results — does not hold for the tool's randomised label-permutation engine. Randomised splits come from the unseeded global RNG ([_permutation_core.py L33-L37](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_permutation_core.py#L33-L37)), the seed is not a parameter of `run_de` and is not recorded (see criterion 1), and no test or documented procedure covers rerunning a randomised analysis to identical results. Replay itself sidesteps this only by scope: it supports `MuData`-returning steps ([_replay.py L271-L274](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_replay.py#L271-L274)) and `run_de` returns a result object rather than a `MuData`, so randomised statistics never enter a replay. The rerun guarantee is thus demonstrated for the deterministic MuData workflows replay covers, but not for the full documented analysis; half met, hence ✗. (The permutation examples that are tested end-to-end happen to use exact-enumeration designs — e.g. the 3-vs-3 comparison in [dea.ipynb L352-L361](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/dea.ipynb#L352-L361) exhausts all 20 splits — which are deterministic by construction.)

- [test_replay.py — identical-hash rerun assertions](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_replay.py#L39-L49)
- [_replay.py — seed enforcement for pca/umap](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_replay.py#L241-L242)
- [provenance.md — Replay](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/provenance.md#L70-L89)

## 3. WRK-STD-EXTTEST: end-to-end tutorial workflows run as tests on example data

The full workflow is exercised end to end by the tutorial notebooks. Five tutorial notebooks are symlinked into `tests/` (`test_tutorual_dda-lfq.ipynb` → `docs/tutorials/dda-lfq.ipynb`, plus dda-tmt, dia-lfq, ptm, flashlfq), and pytest is configured with `addopts = "-q --nbval-lax --nbval-current-env"` ([pyproject.toml L71-L73](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/pyproject.toml#L71-L73)) with `nbval` in the dev extra ([pyproject.toml L36-L42](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/pyproject.toml#L36-L42)), so the notebooks are collected and executed as tests. CI runs the whole suite (`pip install -e ".[dev]"` then `pytest`) on every PR ([release.yml L42-L64](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/.github/workflows/release.yml#L42-L64)). The notebooks run the complete pipeline on example data — e.g. dda-lfq reads Sage output, filters, log-transforms, normalizes, summarizes to protein level and writes `.h5mu` results ([dda-lfq.ipynb L32-L37](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/dda-lfq.ipynb#L32-L37)), and small example datasets are bundled in `data/` (`sage_lfq`, `sage_tmt`, `diann_dia`, `flashlfq`, `fasta`).

Against the cited standards: G5.10 asks that extended tests run under a common framework with other tests; these end-to-end tests do run under the common pytest framework alongside all other tests (they are not switched off by a flag, but they run by default, which is at least as strict). G5.12 asks that conditions needed to run the tests be described in developer documentation; the conditions are described piecemeal rather than in a dedicated developer file — the dev/test dependencies in `pyproject.toml`, the CI recipe in `release.yml`, and the note in the installation guide that the tutorials read example data from URLs and "need network access" ([installation.md L49-L52](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/installation.md#L49-L52)); there is no `CONTRIBUTING.md` or `tests/README.md`, and memory/runtime expectations are not described. Two observations temper but do not overturn the verdict: the notebooks download their example data from the unpinned `dev` branch of the repository ([dda-lfq.ipynb L33](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/dda-lfq.ipynb#L33)) rather than from the tag or the bundled `data/` directory, and the flashlfq tutorial's test symlink is broken at this tag (see Defects noticed), so one of the five end-to-end notebooks cannot run. The core claim — end-to-end tests run the workflow on example data — is met.

- [pyproject.toml — pytest/nbval configuration](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/pyproject.toml#L71-L73)
- [release.yml — CI test job](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/.github/workflows/release.yml#L42-L64)
- [dda-lfq.ipynb — example-data cell](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/dda-lfq.ipynb#L32-L37)

# Defects noticed

- `tests/test_tutorial_flashlfq.ipynb` is a committed symlink to `../docs/tutorials/flashlfq.ipynb`, but that notebook does not exist at tag v0.4.5 (`git ls-files` shows no `docs/tutorials/flashlfq.ipynb`; `test -e` on the symlink reports it broken), so the intended end-to-end test of the FlashLFQ tutorial cannot run as the suite stands. [tests/test_tutorial_flashlfq.ipynb](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_tutorial_flashlfq.ipynb#L1)
- No other code-or-documentation contradictions were noticed. (The unseeded randomised permutation engine is a design gap judged under criteria 1 and 2, not a contradiction of documented behaviour; the replay documentation does not claim randomised steps are reproducible, and `run_de`'s return type keeps it out of replay's scope.)

# Not run

- The tool, its tests and its notebooks were not installed or executed (per the skill's read-only rule). In particular: it was not verified that the nbval notebook tests actually execute successfully in CI — a Jupyter kernel requirement is not explicit in the dev dependency extra — nor that the `dev`-branch data URLs the tutorials download currently resolve.
- The published documentation site (https://bertis-informatics.github.io/msmu/) was not consulted; only documentation inside the repository at the checked-out commit was read.
- Statistical correctness of modules outside this part (normalization, DEA engines, readers, plotting) was not audited beyond what the workflow criteria required.