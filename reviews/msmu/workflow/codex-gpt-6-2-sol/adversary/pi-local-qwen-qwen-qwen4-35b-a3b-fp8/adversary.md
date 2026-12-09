---
title: "msmu — Workflow: adversary review"
author: "Accountable reviewer unspecified (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: msmu
  part: workflow
  reviewed_report:
    harness: codex-cli 0.174.0
    model: undisclosed
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: WRK-REP-RECORD
      outcome: "confirmed"
      reason: "Provenance records versions, defaults and call parameters, but randomised label permutations draw from NumPy's unseeded global RNG and no seed or RNG state is recorded anywhere. See 1."
    - criterion: WRK-REP-RERUN
      outcome: "confirmed"
      reason: "Replay requires one returned MuData per call and run_de returns a separate DeaResult, so DE is outside replay, and no code seeds the RNG for randomised resampling. See 2."
    - criterion: WRK-STD-EXTTEST
      outcome: "confirmed"
      reason: "No test under tests/ combines a search-output reader with a run_de call, and the tutorial notebooks executed by nbval contain no run_de; only documentation notebooks outside testpaths do. See 3."
  feature_checks:
    - label: "pre-execution parameter validation"
      outcome: "confirmed"
      reason: "The replay plan builder checks recorded files, hashes, seeds and signature match before any call executes, and the tutorial documents the prerequisites. See 4."
    - label: "re-entry or restart from any step"
      outcome: "confirmed"
      reason: "read_h5mu restores history without adding an event, tests show resumed normalisation after checkpoint roundtrip, and the case-study docs describe stepwise checkpoints. See 5."
    - label: "Provenance-based replay with content verification"
      outcome: "confirmed"
      reason: "replay() exists, verifies input/output hashes at each step and returns a fresh-history MuData; no existing part row covers whole-workflow replay from recorded history. See 6."
    - label: "Replay script export"
      outcome: "confirmed"
      reason: "to_script() generates editable Python with hash verification from a recorded history; documented in the provenance page and not covered by any existing row. See 7."
    - label: "Recorded software environment export"
      outcome: "confirmed"
      reason: "to_env() exports recorded Python/package versions as requirements.txt or environment.yml; documented and not covered by any existing row. See 8."
  not_run:
    - "Notebook contents, exported scripts and pytest/CI outcomes were not executed; verification is source-level only, matching the reviewed report's own scope."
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

- Components cloned: msmu at `fafd424cfe6f96e45f34524878d6983b5c4d4d82` (tag v0.4.5, matches the report's pinned commit)
- Session read: the session (Codex JSONL, 15 exec calls) shows the reviewer read the qpda-review skill, part list and standards (G5.5, G5.10, G5.12), cloned the repository, then read `pyproject.toml`, `.github/workflows/release.yml`, `docs/how-it-works/provenance.md`, `docs/installation.md`, `mkdocs.yml`, `README.md`, `CHANGELOG.md`, `docs/tutorials/verification.ipynb`, `docs/tutorials/dea.ipynb`, `docs/tutorials/dia-lfq.ipynb`, `docs/tutorials/2024_Fulcher/index.md`, `msmu/_core/_provenance.py`, `msmu/_core/_replay.py`, `msmu/_provenance.py`, `msmu/_read_write/_import.py`, `msmu/_read_write/_reader_registry.py`, `msmu/_tools/_dea.py`, `msmu/_statistics/_permutation_core.py`, `msmu/_statistics/_permutation.py`, and tests `test_replay.py`, `test_hashing_h5mu_metadata.py`, `test_preprocessing_summarisation.py`, `test_statistics_permutation_floor.py`, `test_statistics_permutation_storey.py`, plus targeted `rg` searches for seeds, workflow managers, containers and DE/test coverage. Every command in the report's Method list appears in the session (the session additionally ends with `cat report.md`); nothing of the tool was installed or executed.
- Prompt check: "passed: the session's first user message equals the rendered prompt" (from input/prompt_check.txt)

# Headline

All three verdicts (WRK-REP-RECORD ✗, WRK-REP-RERUN ✗, WRK-STD-EXTTEST ✗) are confirmed against the code at the pinned commit, and all five checked features (two found, three new) are confirmed with no false claims and no duplicates. The central technical claims — no RNG seed captured for randomised differential expression, DE excluded from replay because it returns a non-MuData result, and no test spanning search output to DE results — each survived an adversarial search for counter-evidence.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| WRK-REP-RECORD | ✗ | confirmed | Parameters, defaults and package versions are recorded, but randomised label permutations use the unseeded global NumPy RNG and no seed is captured. See 1. |
| WRK-REP-RERUN | ✗ | confirmed | Replay requires one returned MuData per call; run_de returns DeaResult, so DE results are outside replay, and randomised resampling has no recorded RNG state. See 2. |
| WRK-STD-EXTTEST | ✗ | confirmed | No test under `tests/` runs a search-output reader together with `run_de`, and the nbval-run tutorial notebooks contain no `run_de` call. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| pre-execution parameter validation (found) | confirmed | `_plan()` validates files, hashes, seeds and signatures before execution; the tutorial documents the prerequisites. See 4. |
| re-entry or restart from any step (found) | confirmed | `read_h5mu` preserves history, a test verifies resumed normalisation after checkpoint roundtrip, and the case-study docs show stepwise checkpoints. See 5. |
| Provenance-based replay with content verification (new) | confirmed | `replay()` reruns recorded calls with per-step hash verification; no existing part row covers it. See 6. |
| Replay script export (new) | confirmed | `to_script()` emits editable Python with hash checks from recorded history; not covered by an existing row. See 7. |
| Recorded software environment export (new) | confirmed | `to_env()` exports recorded versions as requirements.txt/environment.yml; not covered by an existing row. See 8. |

# Details

## 1. WRK-REP-RECORD: version and parameter recording, missing DE seed

The cited provenance code exists as described: `_base_environment()` (lines 396–427) collects installed distribution versions and msmu source information; the `log_provenance` wrapper (lines 553–585) binds arguments and applies defaults before building the event's `parameters`; lines 626–666 hash the environment, attach `environment_id`, record the `DeaResult` as `return/DeaResult` output, and store the history on the target/input MuData. The replay planner (lines 241–242) demands an integer `random_state` for `pca`/`umap`, matching the report's claim that those seeds are ordinary recorded parameters. `run_de` (lines 340–394 of `_dea.py`) exposes `n_resamples` and `_force_resample`, but no seed. The randomised path (`resolve_method`/`make_iterations`, `_permutation_core.py` lines 23–37) draws with `np.random.permutation` from the global RNG. My own search for `seed|default_rng|np.random.seed|random_state` across `msmu/_statistics`, `msmu/_tools` and the provenance core found no seed handling beyond `PYTHONHASHSEED` in environment metadata, confirming the omission. The session opened every cited file.

- [Environment metadata](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L396-L427)
- [Parameter capture with defaults](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L553-L585)
- [History attachment](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L626-L666)
- [Replay seed checks](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_replay.py#L241-L242)
- [run_de arguments](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L340-L394)
- [Randomised permutation draws](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_permutation_core.py#L23-L37)

## 2. WRK-REP-RERUN: replay excludes DE and does not restore RNG state

`_plan` (lines 154–161 of `_replay.py`) raises "Replay requires one returned MuData per call" for any event whose output is not a single returned MuData; `run_de`'s docstring (line 394 of `_dea.py`) states the analysis "returns a result object rather than a new `MuData`", and the provenance wrapper special-cases `DeaResult` as a hashed output on the input MuData. So DE results cannot participate in replay. The replay loop (lines 310–323) verifies input and output hashes per step, consistent with the documented 12-significant-digit `msmu-v2` policy (provenance.md lines 25–35). The verification tutorial (lines 163–170 of the executed notebook) documents replay under a matching environment, and `test_real_diann_url_replay_and_script_after_h5mu_reload` (test_replay.py lines 161–195) asserts matching content hashes after replay and exported-script execution on bundled DIA-NN data — preprocessing only, no DE. The dea tutorial's permutation example (lines 352–361) uses `n_resamples=1000` with only 20 distinct splits, so all are enumerated deterministically, exactly as the report says; for genuinely randomised designs the global RNG state is unspecified and replay never seeds it (only the `pca`/`umap` `random_state` check exists). The ✗ against G5.5 is supported.

- [Hash precision policy](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/provenance.md#L25-L35)
- [Replay return-type requirement](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_replay.py#L154-L161)
- [DeaResult contract](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L390-L394)
- [Replay and script test](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_replay.py#L161-L195)
- [Enumerated tutorial example](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/dea.ipynb#L352-L361)
- [Global RNG draws](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_permutation_core.py#L33-L37)

## 3. WRK-STD-EXTTEST: no end-to-end test from search output to DE results

`pyproject.toml` (lines 71–73) sets `testpaths = ["tests"]` with `--nbval-lax --nbval-current-env`; the release workflow (lines 42–64) installs `.[dev]` on Ubuntu/Python 3.13 and runs plain `pytest`, with no opt-in flag for extended tests (relevant to G5.10). I independently searched for counter-evidence: no test file under `tests/` calls both a search-output reader (`read_diann`/`read_sage`/etc.) and `run_de`, and none of the five tutorial notebook tests under `tests/` contains `run_de` at all — `test_tutorial_dia-lfq.ipynb` stops at `to_protein`. The only place the full sequence appears (read_sage → to_protein → run_de) is `docs/tutorials/2024_Fulcher/01_process_protein_data.ipynb`, which is outside `testpaths` and not referenced by any test. `test_real_diann_url_replay_and_script_after_h5mu_reload` covers import, SDRF attachment and log2 transformation through a verified rerun but no DE, and `test_filter_normalisation_pipeline_can_resume_after_h5mu` covers checkpoint resume without DE. The cited installation.md range (lines 50–89) documents dev setup and the strict docs build, with no extended-workflow test instructions (G5.12). The ✗ verdict is supported.

- [Pytest configuration](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/pyproject.toml#L71-L73)
- [Release test job](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/.github/workflows/release.yml#L42-L64)
- [Import-through-replay test](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_replay.py#L161-L195)
- [Checkpoint resume test](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_hashing_h5mu_metadata.py#L63-L88)
- [DE test on fixture data only](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_provenance.py#L306-L315)
- [Documentation checks](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/installation.md#L50-L89)

## 4. Feature: pre-execution parameter validation

The cited range `_replay.py` L225–259 exists and shows the plan-time checks the label requires: input storage and file existence (L225–235), missing-hash rejection (L236–240), the integer-seed requirement for `pca`/`umap` (L241–242), and recorded-parameter/signature matching (L245–254). All of this runs inside `_plan`, which `replay()` (line 293) and `to_script()` (line 425) call before any recorded call executes. The documentation link (verification.ipynb L44–50) describes the verified-replay prerequisites. The session opened both files. Confirmed.

- [Plan-time validation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_replay.py#L225-L259)
- [Documented prerequisites](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/verification.ipynb#L44-L50)

## 5. Feature: re-entry or restart from any step

`read_h5mu` (reader_registry.py L317–328) reads an h5mu checkpoint and "preserves its stored provenance without adding an event", enabling continuation with the next processing call; `mdata.write_h5mu` is the upstream MuData writer, which msmu deliberately enables (see the comment at `msmu/__init__.py` L42). The session-visible test `test_filter_normalisation_pipeline_can_resume_after_h5mu` asserts hash and history equality after checkpoint roundtrip and a warning-free resumed normalisation. The documentation link (2024_Fulcher/index.md L5–18) presents the stepwise notebook workflow with intermediate `h5mu` checkpoints. The report's caveat that re-entry requires saving the intermediate MuData first is accurate. Confirmed.

- [read_h5mu](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_reader_registry.py#L317-L328)
- [Stepwise case-study workflow](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/2024_Fulcher/index.md#L5-L18)

## 6. New feature: Provenance-based replay with content verification

`replay()` (L262–331 of `_replay.py`) exists as described: it plans from a recorded history, checks the environment, re-executes each call with source substitution, verifies input and output hashes against recorded digests (L310–323), and returns a newly computed MuData with fresh history. The documentation link (provenance.md L70–78) describes exactly this. Against the part list's workflow rows, no existing row covers rerunning a whole recorded workflow with hash verification: "re-entry or restart from any step" is checkpoint continuation (verified separately above, and reported as found in its own right), while replay re-executes from original inputs. The label is neutral. Confirmed, not a duplicate.

- [replay implementation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_replay.py#L262-L331)
- [Replay documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/provenance.md#L70-L78)

## 7. New feature: Replay script export

`to_script()` (L384 onward of `_replay.py`; cited L419–446 lands inside its body) generates editable Python source from a recorded history, embedding environment checks and optional hash verification; with a filename it writes the script. The documentation link (provenance.md L80–84) describes it as an editable script that can verify results against original hashes. No existing part row covers script export (it is not a container image, workflow-manager integration, or configuration-file run). Label is neutral. Confirmed.

- [to_script implementation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_replay.py#L419-L446)
- [Script export documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/provenance.md#L80-L84)

## 8. New feature: Recorded software environment export

`to_env()` (defined at L174 of `_provenance.py`; cited L265–299 shows its output construction) exports recorded Python/package versions as `requirements.txt` (uv) or `environment.yml` (conda), with explicit warnings that version pins do not restore sources, builds or uncommitted edits. The documentation link (provenance.md L48–61, especially L60–61 and L86–89) describes the export. A repository test (`tests/test_environment_export.py`) exists for it. No existing part row covers environment-spec export. Label is neutral. Confirmed.

- [to_env implementation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L265-L299)
- [Environment export documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/provenance.md#L48-L61)

# Not run

- Notebook contents, exported scripts, and pytest/CI jobs were not executed; all verification was read-only source inspection, matching the reviewed report's own source-only scope.