---
title: "msmu — Workflow: adversary review"
author: "qpda adversary run (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: msmu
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
      reason: "Environment/parameter recording is real, but no seed is recorded for the permutation DEA, which draws from the unseeded global NumPy RNG. See 1."
    - criterion: WRK-REP-RERUN
      outcome: "confirmed"
      reason: "replay()/to_script() are documented and tested with identical content-hash assertions, and the stochastic tool tests pass random_state=0. See 2."
    - criterion: WRK-STD-EXTTEST
      outcome: "confirmed"
      reason: "Notebook end-to-end tests run in the ordinary pytest suite with no extended-test flag and no CONTRIBUTING.md/tests README, so G5.10 and G5.12 are not met. See 3."
  feature_checks:
    - label: pre-execution parameter validation
      outcome: "confirmed"
      reason: "_validate_run_de_args/_validate_p_adjust and the normalise group_obs/group_var and missing-value checks exist at the cited lines and validate before processing. See 4."
    - label: re-entry or restart from any step
      outcome: "confirmed"
      reason: "read_h5mu preserves stored provenance without adding an event, and the DDA-TMT tutorial documents saving and reloading a checkpoint. See 5."
    - label: workflow reproduction from recorded provenance
      outcome: "confirmed"
      reason: "mm.pv.get_log/replay/to_script/to_env all exist and are documented in provenance.md; no partlist row covers reproduction from provenance. See 6."
  not_run:
    - "I did not run pytest or the tutorial notebooks, so I could not observe the nbval collection or the network data downloads in action; I verified the test configuration, conftest, workflow YAML and notebook sources by reading only."
    - "I did not download the dev-branch example data referenced by the tutorial notebooks, so the network-download run condition itself was only traced in the notebook source."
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

# Method

- Components cloned: msmu at fafd424cfe6f96e45f34524878d6983b5c4d4d82 (tag v0.4.5, annotated tag; clone HEAD matches the report's pinned commit)
- Session read: the session (pi, 238 lines) shows the reviewer cloned the repo at v0.4.5, verified HEAD with `git rev-parse`, and then read or inspected: the qpda-review skill and its references; README.md, docs/index.md, docs/how-it-works/provenance.md, CHANGELOG.md; msmu/_core/_provenance.py (full, plus offsets 563, 643), msmu/_core/_replay.py (full, plus offsets 150, 230, 380), msmu/_tools/_pca.py, _umap.py, _dea.py (plus offsets 341, 355, 460), msmu/_statistics/_permutation.py and _permutation_core.py, msmu/_read_write/_reader_registry.py (offset 317), msmu/_preprocessing/_normalise.py (full read); tests/conftest.py, test_replay.py, test_tools_pca_umap_dea.py, test_hashing_h5mu_metadata.py, pyproject.toml, .github/workflows/release.yml; grep sweeps for docker/apptainer/nextflow/snakemake/config/seed/extended-tests/CONTRIBUTING, an `ls -la` of the tests/ tutorial symlinks, `python3 -c` JSON parses of verification.ipynb and dda-tmt.ipynb, and `nl -ba` line-range verifications of every cited anchor. Nothing of the tool was installed or executed; the only interpreters run were python3/ruby for JSON/YAML parsing of report and notebook text, which do not execute tool code.
- Prompt check: "passed: the session's first user message equals the rendered prompt" (input/prompt_check.txt)

# Headline

All three verdicts are confirmed and both found features plus the one new feature are confirmed, with no false feature claims: every cited evidence link opens at the pinned commit and shows what the report says, and the session shows the reviewer actually opened all of them. I searched for counter-evidence — an alternative seed recording, a hidden extended-test gate, a developer doc, a partlist row covering provenance reproduction — and found none.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| WRK-REP-RECORD | ✗ | confirmed | Versions/parameters are recorded, but the permutation DEA has no recorded seed. See 1. |
| WRK-REP-RERUN | ✓ | confirmed | replay()/to_script() reruns are documented and hash-equality tested; G5.5 seed use in stochastic tests holds. See 2. |
| WRK-STD-EXTTEST | ✗ | confirmed | Notebook end-to-end tests are ungated and undocumented in developer docs (G5.10, G5.12 unmet). See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| pre-execution parameter validation | confirmed | Validation functions exist at the cited lines and run before processing. See 4. |
| re-entry or restart from any step | confirmed | read_h5mu preserves provenance; tutorial documents reload-and-continue. See 5. |
| workflow reproduction from recorded provenance | confirmed | replay/to_script/to_env/get_log exist, documented, and not covered by any partlist row. See 6. |

# Details

## 1. WRK-REP-RECORD: recording is real; the DEA seed is genuinely missing

I checked the recording side first, looking for reasons the ✗ might be too harsh. `_base_environment()`/`_environment()` do record the Python version, OS, all package versions, the `msmu` commit and dirty state, plus numpy error and thread settings ([_provenance.py L396-L446](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L396-L446)), and the `log_provenance` decorator serialises bound arguments into `event["parameters"]` ([_provenance.py L573-L585](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L573-L585)). Seeds exist only as explicit parameters: `pca` ([_pca.py L22](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_pca.py#L22)) and `umap` ([_umap.py L25](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_umap.py#L25)), with replay requiring a recorded integer seed for them ([_replay.py L241-L242](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_replay.py#L241-L242)). The counter-evidence hunt: I grepped the whole package for seed/random-state handling and found no RNG-state or global-seed recording anywhere (only `PYTHONHASHSEED` in thread settings and the `random_state` parameters); `run_de`'s signature ([_dea.py L341-L357](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L341-L357)) has no seed parameter, and `make_iterations` draws from the unseeded global RNG ([_permutation_core.py L33-L37](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_permutation_core.py#L33-L37)). The ✗ stands.

## 2. WRK-REP-RERUN: documented, tested, and the seed caveat is fair

I looked for what the reviewer might have overstated. `replay()` exists and returns a fresh `MuData` ([_replay.py L262-L287](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_replay.py#L262-L287)), `to_script()` exists ([_replay.py L384-L392](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_replay.py#L384-L392)), and provenance.md documents both plus `to_env()` ([provenance.md L70-L88](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/provenance.md#L70-L88)). The tests do assert identical content hashes: [test_replay.py L39-L49](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_replay.py#L39-L49) (including a re-replay) and [test_concat_replay.py L67-L68](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_concat_replay.py#L67-L68) (original, replayed and scripted results all hash-equal). G5.5 holds where randomness is involved: the pca/umap tests pass `random_state=0` ([test_tools_pca_umap_dea.py L16-L30](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_tools_pca_umap_dea.py#L16-L30)). The `DeaResult` limitation the report notes is real: outputs are recorded under `return/DeaResult` ([_provenance.py L646-L650](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L646-L650)) and replay requires one returned `MuData` per call ([_replay.py L158-L161](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_replay.py#L158-L161)); treating this as a documented limitation rather than a criterion failure is defensible, since the criterion asks for identical results "shown by a test or documented procedure" and the supported workflow has both. ✓ confirmed.

## 3. WRK-STD-EXTTEST: no gate, no developer documentation

I searched for anything that could rescue the ✗. The test config does enable nbval over `tests/` ([pyproject.toml L71-L73](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/pyproject.toml#L71-L73)) and CI runs plain `pytest` ([release.yml L42-L64](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/.github/workflows/release.yml#L42-L64)); the tutorial symlinks in `tests/` (four `test_tutorial_*.ipynb` plus the misspelled one) are collected by that run. G5.10: no extended-test flag exists anywhere — the only environment variables in the suite are `NUMBA_DISABLE_CACHE` (conftest) and `MSMU_REGEN_READER_GOLDENS` (golden regeneration), neither gates the notebook tests, and no skip markers gate them in conftest. G5.12: a `find` confirms the only README in the repo is the top-level `README.md`; there is no `CONTRIBUTING.md` or `tests/README.md`, while the tutorials do have run conditions (dev-branch raw-GitHub data URLs, confirmed by grep in dda-tmt.ipynb; embedded png rendering output). The end-to-end tests exist but neither standard is met, so ✗ is correct.

## 4. Pre-execution parameter validation: found, at the cited lines

`_validate_run_de_args` raises on an invalid `stat_method`, delegates to `_validate_p_adjust`, rejects `limma` without an explicit `expr`, rejects interaction/covariates for permutation methods, and rejects non-positive `n_resamples` — all before the analysis runs ([_dea.py L463-L496](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L463-L496)). The normalise path validates `group_obs`/`group_var` presence and missing group values ([_normalise.py L185-L193](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L185-L193)) and documents "Missing group values are rejected" in its docstring ([_normalise.py L124-L126](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L124-L126)). This is function-level validation before processing begins, matching the row's scope.

## 5. Re-entry or restart from any step: found

`read_h5mu` reads an h5mu file and "preserves its stored provenance without adding an event" ([_reader_registry.py L317-L328](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_reader_registry.py#L317-L328)), so a reloaded MuData carries its history and can be continued. The DDA-TMT tutorial documents the checkpoint workflow: "save MuData object into an h5mu file … reload the processed data in future sessions without repeating the entire analysis pipeline" ([dda-tmt.ipynb L968-L973](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/dda-tmt.ipynb#L968-L973)). The claim "re-entry or restart from an intermediate step" is supported at the saved-checkpoint granularity the tool offers.

## 6. Workflow reproduction from recorded provenance: exists, neutral label, not a duplicate

All four API functions named in the label exist: `get_log` and `to_env` ([_provenance.py L145, L174](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L145)), `replay` and `to_script` ([_replay.py L262, L384](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_replay.py#L262)), all re-exported through `msmu.pv` ([_provenance.py facade L1-L7](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_provenance.py#L1-L7), wired in `msmu/__init__.py`). The evidence range [_replay.py L262-L332] and documentation range [provenance.md L70-L88] both show the claimed code and text. The label is neutral and descriptive. Duplicate check against the part list: the workflow rows cover config-file runs, containers, validation, re-entry/restart, and workflow-manager integration; the only provenance/reproduction-adjacent rows elsewhere are per-value provenance (TRN-PRV-VALUE), step provenance (TRN-PRV-STEP) and publication-code reproduction (TRN-STD-REPRO), none of which covers rerunning a recorded workflow from provenance. Not a duplicate.

The report's one defect claim also checks out: `tests/test_tutorual_dda-lfq.ipynb` is a real symlink name ("tutorual"), alongside correctly spelled `test_tutorial_*.ipynb` links.

# Not run

- I did not run pytest or the tutorial notebooks, so I could not observe nbval collection or the notebook data downloads in action; the test configuration, conftest, CI workflow and notebook sources were verified by reading only.
- I did not download the dev-branch example data referenced by the tutorials, so the network-download run condition was traced in source only.
- I could not execute msmu to observe provenance recording at runtime; all recording claims rest on the source at the pinned commit, as in the report.