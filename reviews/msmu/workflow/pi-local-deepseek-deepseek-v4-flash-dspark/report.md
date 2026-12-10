---
title: "msmu — Workflow: AI-assisted part review"
author: "qpda-review (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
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
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: WRK-REP-RECORD
      verdict: "✗"
      reason: "Records tool version and parameters, but random seeds are only recorded where they are explicit parameters (pca/umap); the label-permutation DEA uses the global NumPy RNG with no recorded seed. See 1."
    - criterion: WRK-REP-RERUN
      verdict: "✓"
      reason: "replay()/to_script() rerun the recorded file-backed workflow and tests assert identical content hashes, with deterministic data and a recorded integer random_state for pca/umap. See 2."
    - criterion: WRK-STD-EXTTEST
      verdict: "✗"
      reason: "End-to-end tutorial notebooks run the workflow on example data, but they are not gated behind an extended-test flag (G5.10) and their run conditions (network data download, figure rendering) are not documented in a CONTRIBUTING.md/tests README (G5.12). See 3."
  features:
    - label: full run without interaction, from a configuration file
      status: "not found"
    - label: container image (Docker, Apptainer)
      status: "not found"
    - label: pre-execution parameter validation
      status: "found"
      implementation: "Function-level argument validation before processing (e.g. run_de's _validate_run_de_args/_validate_p_adjust; normalise's group_obs/group_var and missing-value checks)"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L463-L496"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L125"
    - label: re-entry or restart from any step
      status: "found"
      implementation: "read_h5mu preserves the recorded provenance, and continuing to process a reloaded MuData resumes the workflow at that checkpoint; replay()/to_script() rerun the recorded workflow from the original inputs"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_reader_registry.py#L317-L327"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/dda-tmt.ipynb#L969-L973"
    - label: workflow manager integration (Nextflow, Snakemake)
      status: "not found"
  new_features:
    - label: workflow reproduction from recorded provenance
      implementation: "mm.pv.get_log / mm.pv.replay / mm.pv.to_script / mm.pv.to_env"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_replay.py#L262-L332"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/provenance.md#L70-L88"
  defects:
    - summary: "One tutorial test symlink is misspelled 'test_tutorual_dda-lfq.ipynb' (tutorual for tutorial)."
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_tutorual_dda-lfq.ipynb"
  not_run:
    - "Nothing of the tool was installed or executed; no tests, scripts, examples or builds were run. All evidence is source-traced (read, not executed)."
    - "I could not confirm that the end-to-end tutorial notebooks are actually collected and pass under nbval in CI, because I did not run pytest; I only read the test configuration (pyproject addopts) and the notebook sources."
    - "I did not download the example data that the tutorial notebooks reference from the dev-branch URLs, so I could not verify the network-download behaviour; I only read the URLs in the notebook source."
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

qpda-review, from https://github.com/wolski/qpda-partlist-review.git at 6aea1008b820ad496bed458029f7cac4f8bb2316.

# Method

- Components cloned: msmu at fafd424cfe6f96e45f34524878d6983b5c4d4d82 (tag v0.4.5, an annotated tag resolving to this commit).
- Commands run, verbatim, with their exit status:
  - `git clone --depth 1 --branch v0.4.5 https://github.com/bertis-informatics/msmu src/msmu` — exit 0 (warning: tag v0.4.5 is an annotated tag, not a commit; the detached HEAD is the commit below).
  - `git -C src/msmu rev-parse HEAD` — exit 0, output `fafd424cfe6f96e45f34524878d6983b5c4d4d82`.
  - Read-only inspection commands (`ls`, `find`, `grep`, `nl`/`sed -n` via the read tool) on the repository and the skill references.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repository were modified.

# Headline

`msmu` runs a full analysis as a sequence of Python API calls over a `MuData` container; it does not provide a config-file-driven full run, a container image, or a workflow-manager integration. Its distinctive workflow capability is command provenance: supported calls record the tool/package versions, parameters, lineage, and content hashes in `mdata.uns["_log"]`, from which `replay()` and `to_script()` rerun or regenerate the workflow and `to_env()` exports the recorded environment. Verdicts: WRK-REP-RERUN is met, while WRK-REP-RECORD and WRK-STD-EXTTEST are not.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| WRK-REP-RECORD | ✗ | Records tool version and parameters, but random seeds are only recorded where they are explicit parameters (pca/umap); the label-permutation DEA uses the global NumPy RNG with no recorded seed. See 1. |
| WRK-REP-RERUN | ✓ | replay()/to_script() rerun the recorded file-backed workflow and tests assert identical content hashes, with deterministic data and a recorded integer random_state for pca/umap. See 2. |
| WRK-STD-EXTTEST | ✗ | End-to-end tutorial notebooks run the workflow on example data, but they are not gated behind an extended-test flag (G5.10) and their run conditions (network data download, figure rendering) are not documented in a CONTRIBUTING.md/tests README (G5.12). See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| full run without interaction, from a configuration file | not found | |
| container image (Docker, Apptainer) | not found | |
| pre-execution parameter validation | found | [run_de argument validation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L463-L496), [normalise group/missing-value checks](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L185-L191), [documented in the normalise docstring](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L125) |
| re-entry or restart from any step | found | [read_h5mu preserves provenance](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_reader_registry.py#L317-L327), [reload checkpoint tutorial](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/dda-tmt.ipynb#L969-L973) |
| workflow manager integration (Nextflow, Snakemake) | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| workflow reproduction from recorded provenance | [mm.pv.replay / to_script](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_replay.py#L262-L332), [documented in provenance.md](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/provenance.md#L70-L88) |

# Details

## 1. WRK-REP-RECORD: Tool version, parameters and random seeds recorded with the results

`msmu` records execution provenance in `mdata.uns["_log"]`. The environment record built at the start of each recorded call captures the Python version, OS and architecture, every installed package version (including `msmu` itself) and the `msmu` source commit and dirty state, and stores it keyed by a content hash:

- [_provenance.py: `_base_environment()` / `_environment()`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L396-L428)
- [_provenance.py: `_environment()` records numpy error and thread settings](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L430-L446)

The same `log_provenance` decorator serialises each function's bound arguments (including defaults) into `event["parameters"]`, so the parameters of every supported call are recorded:

- [_provenance.py: event dict with `parameters`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L575-L585)

Random seeds, however, are only recorded where they are an explicit parameter. `pca()` and `umap()` take `random_state`, and `replay()` requires it to be a recorded integer; this seed is serialised as a normal parameter:

- [_pca.py: `random_state` parameter](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_pca.py#L22)
- [_umap.py: `random_state` parameter](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_umap.py#L25)
- [_replay.py: replay requires a recorded integer random_state for pca/umap](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_replay.py#L241-L242)

The label-permutation DEA path, in contrast, draws its null from the global NumPy RNG without a seed, and `run_de()` has no seed parameter to record:

- [_permutation_core.py: `make_iterations` uses `np.random.permutation`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_permutation_core.py#L33-L37)
- [_dea.py: `run_de` signature has no random-state parameter; `n_resamples` is recorded but is not a seed](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L341-L357)

So the tool version and parameters are recorded, and `random_state` is recorded where it exists; but the random seed of the stochastic permutation test is not. Because there is no partial, this criterion is ✗. (Separately, `run_de` returns a `DeaResult` rather than a `MuData`, and the provenance records it under `return/DeaResult`; see 2.)

## 2. WRK-REP-RERUN: Rerunning with the same inputs and parameters gives identical results, shown by a test or documented procedure

`msmu` documents and tests rerunning the recorded workflow. `replay()` reruns the recorded file-backed workflow and returns a new `MuData` with fresh history; `to_script()` generates an editable Python script; `to_env()` exports the recorded environment:

- [_replay.py: `replay()`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_replay.py#L262-L332)
- [_replay.py: `to_script()`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_replay.py#L384-L388)
- [provenance.md: "Replay" documents `replay`, `to_script`, `to_env`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/provenance.md#L70-L88)
- [verification tutorial: replay and script export](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/verification.ipynb#L167-L170)

The tests assert that replaying a recorded workflow reproduces the identical content hash, and that a re-replay does so again:

- [test_replay.py: `test_replay_roundtrip_leaves_original_unchanged`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_replay.py#L39-L49)
- [test_concat_replay.py: concat replay asserts equal hashes for original, replayed and scripted results](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_concat_replay.py#L67-L68)

These correctness tests use deterministic data and, where randomness is involved (`pca`/`umap`), the tests pass an explicit `random_state=0`, which satisfies G5.5 (correctness tests run with a fixed random seed):

- [test_tools_pca_umap_dea.py: pca/umap tests pass random_state=0](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_tools_pca_umap_dea.py#L16-L27)

Limitation worth noting: replay and `to_script` only support calls that return a single `MuData`; `run_de` returns a `DeaResult`, which is recorded under the `return/DeaResult` role and is therefore rejected by replay's one-returned-`MuData` check:

- [_provenance.py: DEA output recorded as `return/DeaResult`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L648-L649)
- [_replay.py: replay requires one returned MuData per call](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_replay.py#L158-L161)

This is a documented limitation (the verification tutorial says replay supports "supported operations that return a `MuData`"), so it does not fail the criterion; the supported workflow reruns reproducibly.

## 3. WRK-STD-EXTTEST: End-to-end tests run the workflow on example data (G5.10, G5.12)

`msmu` runs its tutorial notebooks as end-to-end tests. The `pyproject.toml` test configuration enables `nbval` and the test path collects the notebook files that are symlinked into `tests/` (`test_tutorial_*.ipynb`); the release workflow runs `pytest`:

- [pyproject.toml: `testpaths` and `addopts` with `--nbval-lax --nbval-current-env`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/pyproject.toml#L72-L73)
- [release.yml: CI test job runs `pytest`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/.github/workflows/release.yml#L42-L64)

The tutorial notebooks run the whole pipeline on example data (e.g. the DDA-TMT tutorial reads Sage output, attaches SDRF, filters, normalises, summarises to peptide/protein, and writes the processed object):

- [dda-tmt.ipynb: reads Sage output and runs the pipeline (filter, normalise, summarise, write)](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/dda-tmt.ipynb#L334-L336)

However, the cited standards are not met:

- **G5.10** (extended tests switched on by a flag such as `MYPKG_EXTENDED_TESTS`): the end-to-end notebook tests are part of the ordinary `pytest` run; there is no extended-test flag. The only environment variables in the suite are `NUMBA_DISABLE_CACHE` and the golden-regeneration `MSMU_REGEN_READER_GOLDENS`, neither of which gates the end-to-end tests. (See the absence of any `EXTENDED_TESTS` flag across `pyproject.toml`, the workflow, and the tests.)
- **G5.12** (conditions for running extended tests documented in developer documentation such as `CONTRIBUTING.md` or `tests/README.md`): there is no `CONTRIBUTING.md`, `tests/README.md`, or equivalent developer documentation. The tutorial notebooks fetch their example data from `dev`-branch raw GitHub URLs (and set `plotly` to render `png`), which are run conditions that are not documented in a developer-facing file.

Because the end-to-end tests exist but are neither flag-gated (G5.10) nor have their run conditions documented (G5.12), the criterion is ✗.

# Defects noticed

- The DDA-LFQ tutorial test symlink is misspelled `test_tutorual_dda-lfq.ipynb` ("tutorual" instead of "tutorial"); the notebook is still present in `tests/`, but the filename is inconsistent with the other `test_tutorial_*.ipynb` links. ([tests/test_tutorual_dda-lfq.ipynb](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_tutorual_dda-lfq.ipynb))

# Not run

- Nothing of the tool was installed or executed; no tests, scripts, examples or builds were run. All evidence is source-traced (read, not executed).
- I could not confirm that the end-to-end tutorial notebooks are actually collected and pass under nbval in CI, because I did not run `pytest`; I only read the test configuration (`pyproject.toml` addopts) and the notebook sources.
- I did not download the example data that the tutorial notebooks reference from the `dev`-branch raw GitHub URLs, so I could not verify the network-download behaviour; I only read the URLs in the notebook source.
- I could not confirm whether `pca`/`umap` replay across a full checkpoint round-trip is exercised by a test, because no replay test for those functions appears in `test_replay.py`/`test_concat_replay.py`.
