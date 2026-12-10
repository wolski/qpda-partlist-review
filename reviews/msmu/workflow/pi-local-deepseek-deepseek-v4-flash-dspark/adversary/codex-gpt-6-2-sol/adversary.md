---
title: "msmu — Workflow: adversary review"
author: "qpda-adversary-review (AI-assisted, Codex version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: msmu
  part: workflow
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: Codex version unavailable
  model: GPT-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: WRK-REP-RECORD
      outcome: "confirmed"
      reason: "Randomized label permutation uses NumPy’s global RNG, and the recorded call has no seed parameter. See 1."
    - criterion: WRK-REP-RERUN
      outcome: "disputed"
      reason: "The hash-equality tests cover deterministic workflows, and the cited seeded PCA and UMAP tests only check output structure. See 2."
    - criterion: WRK-STD-EXTTEST
      outcome: "disputed"
      reason: "The cited notebook range shows the import alone, even though the wider notebook and test configuration support the standards finding. See 3."
  feature_checks:
    - label: "pre-execution parameter validation"
      outcome: "confirmed"
      reason: "DEA and normalization check parameters before analysis, and normalization documents rejecting missing grouping values. See 4."
    - label: "re-entry or restart from any step"
      outcome: "confirmed"
      reason: "The documented H5MU checkpoint supports re-entry from a saved intermediate state, as tested by continuing normalization. See 5."
    - label: "workflow reproduction from recorded provenance"
      outcome: "confirmed"
      reason: "The public API reconstructs supported workflows from recorded calls and original inputs, a capability distinct from checkpoint re-entry. See 6."
  not_run:
    - "Tool installation, test collection and execution, replay, and generated-script execution were outside the read-only review. CI notebook collection and pass status were therefore unverified."
    - "Example-data downloads and PNG rendering were not exercised, so their runtime behavior was unverified."
    - "The Codex harness version and exact model variant were unavailable in the session metadata."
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

- Components cloned: msmu at `fafd424cfe6f96e45f34524878d6983b5c4d4d82` (v0.4.5).
- Session read:
  - The reviewer ran the reported shallow clone and `git -C src/msmu rev-parse HEAD`. The results show the pinned commit. The final `git status --porcelain` returned no changes.
  - Direct repository reads, with paths relative to `src/msmu`: `README.md`, `msmu/__init__.py`, `docs/index.md`, `docs/how-it-works/provenance.md`, `msmu/_provenance.py`, `msmu/_core/_provenance.py`, `msmu/_core/_replay.py`, `tests/conftest.py`, `tests/test_replay.py`, `pyproject.toml`, `.github/workflows/release.yml`, `msmu/_tools/_pca.py`, `msmu/_tools/_umap.py`, `msmu/_statistics/_permutation.py`, `msmu/_statistics/_permutation_core.py`, `msmu/_tools/_dea.py`, `CHANGELOG.md`, `tests/test_hashing_h5mu_metadata.py`, `tests/test_tools_pca_umap_dea.py`, `docs/how-it-works/dea.md`, `msmu/_read_write/_base_reader.py`, `msmu/_preprocessing/_normalise.py`, `tests/test_docs_notebook_links.py`, `tests/test_concat_replay.py`, `docs/tutorials/verification.ipynb`, `docs/tutorials/dda-tmt.ipynb`, `msmu/_read_write/_reader_registry.py`. The session also shows numbered shell reads of replay source, the verification notebook, and the PCA and UMAP tests, plus listings and searches of the repository, CI configuration, tests, symlinks and documentation.
  - The reviewer opened the review skill, part list, report template and general standards, listed their directories and searched the standards. The reviewer used `python3 -c` to parse notebook JSON and print cells as text. The reviewer wrote, edited, reread and searched `report.md`, used Python and Ruby to attempt YAML validation, and used `ls` and `wc` for the final artifact check. The session also records skill checkout metadata checks, a pi environment and version check, and date lookup.
- Prompt check: “passed: the session's first user message equals the rendered prompt”

# Headline

One verdict was confirmed and two were disputed. All three reported features were confirmed, with zero false feature claims. The session shows source inspection and notebook text extraction without installation or execution of msmu.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| WRK-REP-RECORD | ✗ | confirmed | Randomized label permutation uses NumPy’s global RNG, and the recorded call has no seed parameter. See 1. |
| WRK-REP-RERUN | ✓ | disputed | The hash-equality tests cover deterministic workflows, and the cited seeded PCA and UMAP tests only check output structure. See 2. |
| WRK-STD-EXTTEST | ✗ | disputed | The cited notebook range shows the import alone, even though the wider notebook and test configuration support the standards finding. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| pre-execution parameter validation | confirmed | DEA and normalization check parameters before analysis, and normalization documents rejecting missing grouping values. See 4. |
| re-entry or restart from any step | confirmed | The documented H5MU checkpoint supports re-entry from a saved intermediate state, as tested by continuing normalization. See 5. |
| workflow reproduction from recorded provenance | confirmed | The public API reconstructs supported workflows from recorded calls and original inputs, a capability distinct from checkpoint re-entry. See 6. |

# Details

## 1. WRK-REP-RECORD: Seed recording for randomized permutation

The reviewer read the provenance implementation, both embedding signatures, the replay seed check, the DEA entry point and the permutation implementation. Provenance binds arguments and applies defaults before serializing supported parameters, and the environment records installed package versions. PCA and UMAP expose `random_state`, and replay requires an integer for these operations. The documented label-permutation methods in `run_de` expose a resample count. When the algorithm selects randomized sampling, it draws from the global NumPy RNG without carrying a seed or RNG state into the log. Exact enumeration is a separate deterministic path.

- [Environment capture and recorded parameters](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L396-L446)
- [Argument binding and parameter serialization](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L553-L585)
- [DEA signature and documented methods](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L340-L378)
- [Permutation iteration generation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_permutation_core.py#L23-L37)

## 2. WRK-REP-RERUN: Scope of the identical-result assertions

The session opened every cited file. The replay and concat tests do assert content-hash equality for deterministic workflows, including execution of an exported concat script in the test design. The separate PCA and UMAP tests pass `random_state=0` as G5.5 prescribes for stochastic correctness tests, then assert the presence and shape of output fields. Those assertions do not establish that replay reproduces either embedding. The replay test for unseeded UMAP asserts rejection of a modified history. The cited verification notebook lines 167–170 introduce replay only, with script export introduced later at lines 354–357. The source does implement hash-verified replay for supported histories, and documents the one-`MuData` return boundary that excludes the DEA result. The dispute concerns the report's broader seeded-replay evidence and its tutorial citation.

- [Deterministic replay fixture and hash-equality assertions](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_replay.py#L22-L49)
- [Concat results compared with replay and script results](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_concat_replay.py#L62-L72)
- [Seeded PCA and UMAP output assertions](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_tools_pca_umap_dea.py#L16-L30)
- [Unseeded UMAP rejection test](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_replay.py#L198-L206)
- [Cited verification tutorial passage](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/verification.ipynb#L167-L170)
- [Script export in the same tutorial](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/verification.ipynb#L352-L357)
- [Replay output restriction](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_replay.py#L155-L161)

## 3. WRK-STD-EXTTEST: Notebook citation and extended-test settings

The reviewer opened the cited CI and pytest configuration and inspected the tutorial as JSON. The release job invokes ordinary `pytest` with nbval enabled by default. A search of configuration, CI, tests and developer documentation found no switch for enabling notebook tests under G5.10 and no developer guidance covering the data and rendering prerequisites under G5.12. That supports the substantive standards finding. The report's cited notebook lines 334–336 show the Sage import followed by a MaxQuant comment. Filtering, normalization, summarization and output writing appear later in the notebook. That range fails to show the pipeline attributed to it, so the verdict is disputed under the citation rule. The separately reported DDA-LFQ symlink spelling is correct as quoted and the link targets the tutorial.

- [Default nbval settings](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/pyproject.toml#L71-L73)
- [Release job test invocation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/.github/workflows/release.yml#L42-L64)
- [Cited input cell](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/dda-tmt.ipynb#L332-L337)
- [Filtering step](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/dda-tmt.ipynb#L525-L527)
- [Normalization section](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/dda-tmt.ipynb#L537-L543)
- [Protein summarization section](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/dda-tmt.ipynb#L787-L793)
- [Final H5MU write](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/dda-tmt.ipynb#L987-L990)
- [Reported DDA-LFQ symlink](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_tutorual_dda-lfq.ipynb)

## 4. pre-execution parameter validation: Public entry points

`run_de` invokes the cited validator before constructing analysis inputs. The helper validates statistic choice, adjustment method, method-specific arguments and resample count. Normalization checks the supplied group columns and rejects missing sample-group assignments before computing normalization. The cited docstring states the missing-value rule.

- [DEA entry-point validation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L404-L415)
- [DEA validation helper](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L463-L496)
- [Normalization documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L118-L129)
- [Normalization checks](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L185-L196)

## 5. re-entry or restart from any step: Saved intermediate state

The linked tutorial documents saving and reloading a processed object to avoid repeating earlier processing. The reader preserves its stored provenance. The round-trip test compares the restored hash and history, then performs another normalization and checks that the new event descends from the saved head. This meets the part-list scope of re-entering from an intermediate step. Re-entry depends on having saved the intermediate object.

- [Checkpoint documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/dda-tmt.ipynb#L969-L973)
- [H5MU reader](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_read_write/_reader_registry.py#L317-L328)
- [Checkpoint re-entry test](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_hashing_h5mu_metadata.py#L63-L88)

## 6. workflow reproduction from recorded provenance: Replay from the original inputs

The neutral proposed label matches the public functions. The cited replay implementation rebuilds supported file-backed histories from the recorded inputs and arguments and verifies hashes by default. The public provenance API also exposes decoded log inspection, editable script generation and environment version export. The provenance guide documents these roles. The closest existing Workflow feature row is “re-entry or restart from any step,” which covers continuing from an intermediate state. Reconstructing the recorded chain from its original inputs has a distinct scope.

- [Replay implementation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_replay.py#L262-L332)
- [Public provenance exports](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_provenance.py#L1-L7)
- [Provenance reproduction guide](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/provenance.md#L70-L89)

# Not run

- Tool installation, test collection and execution, replay, and generated-script execution were outside the read-only review. CI notebook collection and pass status were therefore unverified.
- Example-data downloads and PNG rendering were not exercised, so their runtime behavior was unverified.
- The Codex harness version and exact model variant were unavailable in the session metadata.
